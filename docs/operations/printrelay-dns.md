# PrintRelay DNS integration

AdGuard Home API rewrites (managed in the running service):

- bambuddy.home.arpa -> 192.168.0.240 (Caddy)
- printrelay.home.arpa -> 192.168.0.240 (Caddy)
- mqtt.home.arpa -> 192.168.0.240 (Caddy HTTPS MQTTX Web and WSS route; no LAN TCP MQTT port)

The browser viewer is served at `https://mqtt.home.arpa`. Its MQTT WebSocket endpoint is `wss://mqtt.home.arpa/mqtt` on port 443. The broker TCP listener remains private on Docker `mqtt_bus`; Caddy is also attached to that network for the WebSocket route. These rewrites were applied via AdGuard's API; its credential-bearing live YAML is not tracked in Git.
