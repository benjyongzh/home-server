"""Small read-only bridge from Bambuddy and Mosquitto into Homepage Custom API widgets."""
from __future__ import annotations

import json
import math
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import httpx
import paho.mqtt.client as mqtt

BAMBUDDY_URL = os.getenv('BAMBUDDY_URL', 'http://bambuddy:8000')
MQTT_HOST = os.getenv('MQTT_HOST', 'mqtt-broker')
MQTT_TOPICS = {
    '$SYS/broker/clients/connected': 'connected_clients',
    '$SYS/broker/messages/received': 'messages_received',
    '$SYS/broker/messages/sent': 'messages_sent',
}
lock = threading.Lock()
state = {
    'bambuddy': {'printer_state': '—', 'progress': '—', 'remaining': '—', 'print_totals': '—'},
    'mosquitto': {'connected_clients': None, 'messages_received': None, 'messages_sent': None},
}


def summarize(printers: list[dict], statuses: list[dict], stats: dict) -> dict:
    result = {'printer_state': 'No printers', 'progress': '—', 'remaining': '—',
              'print_totals': stats.get('total_prints', 0)}
    if not printers:
        return result
    active = [item for item in statuses if str(item.get('state', '')).upper() in
              ('RUNNING', 'PRINTING', 'PREPARING', 'PAUSED')]
    current = active[0] if active else statuses[0] if statuses else None
    if current is None:
        result['printer_state'] = 'No live status'
        return result
    name = current.get('name') or next((item.get('name') for item in printers if item.get('id') == current.get('id')), 'Printer')
    status = 'Offline' if current.get('connected') is False else str(current.get('state') or 'Unknown').replace('_', ' ').title()
    result['printer_state'] = f'{name}: {status}' if len(printers) > 1 else status
    if len(active) > 1:
        result['printer_state'] += f' (+{len(active) - 1})'
    if active:
        progress = current.get('progress')
        remaining = current.get('remaining_time')
        if isinstance(progress, (int, float)):
            result['progress'] = f'{round(progress)}%'
        if isinstance(remaining, (int, float)):
            result['remaining'] = f'{math.ceil(max(0, remaining) / 60)} min'
    return result


def poll_bambuddy() -> None:
    key = Path('/run/secrets/bambuddy_api_key').read_text().strip()
    with httpx.Client(base_url=BAMBUDDY_URL, timeout=5, trust_env=False,
                      headers={'X-API-Key': key}) as client:
        while True:
            try:
                printers_response = client.get('/api/v1/printers/')
                printers_response.raise_for_status()
                printers = printers_response.json()
                statuses = []
                for printer in printers:
                    response = client.get(f"/api/v1/printers/{printer['id']}/status")
                    response.raise_for_status()
                    statuses.append(response.json())
                stats_response = client.get('/api/v1/archives/stats')
                stats_response.raise_for_status()
                update = summarize(printers, statuses, stats_response.json())
            except (httpx.HTTPError, ValueError, KeyError):
                update = {'printer_state': 'Unavailable', 'progress': '—',
                          'remaining': '—', 'print_totals': '—'}
            with lock:
                state['bambuddy'] = update
            time.sleep(15)


def poll_mosquitto() -> None:
    password = Path('/run/secrets/mqtt_password').read_text().strip()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id='homepage-metrics', clean_session=True)
    client.username_pw_set('homepage-metrics', password)
    client.reconnect_delay_set(min_delay=1, max_delay=30)

    def connected(client, userdata, flags, reason, properties):
        if not reason.is_failure:
            for topic in MQTT_TOPICS:
                client.subscribe(topic)

    def disconnected(client, userdata, flags, reason, properties):
        with lock:
            state['mosquitto'] = {field: None for field in MQTT_TOPICS.values()}

    def message(client, userdata, packet):
        field = MQTT_TOPICS.get(packet.topic)
        if field:
            try:
                value = int(packet.payload)
            except ValueError:
                return
            with lock:
                state['mosquitto'][field] = value

    client.on_connect = connected
    client.on_disconnect = disconnected
    client.on_message = message
    client.connect_async(MQTT_HOST, 1883)
    client.loop_forever(retry_first_connection=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route = urlsplit(self.path).path
        if route == '/health':
            body = {'status': 'ok'}
        elif route in ('/bambuddy', '/mosquitto'):
            with lock:
                body = dict(state[route[1:]])
        else:
            self.send_error(404)
            return
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        pass


if __name__ == '__main__':
    threading.Thread(target=poll_bambuddy, daemon=True).start()
    threading.Thread(target=poll_mosquitto, daemon=True).start()
    ThreadingHTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
