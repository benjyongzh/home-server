# MQTTX Web viewer

This pinned MQTTX Web container is served by Caddy at `https://mqtt.home.arpa`. Caddy Basic auth protects the page. Sign in with the PrintRelay/Bambuddy admin username and password. In MQTTX Web, create a connection with WebSocket Secure, host `mqtt.home.arpa`, port `443`, path `/mqtt`, and the same MQTT username and password. Subscribe to `#` for application topics and `$SYS/#` for broker statistics. The account is read-only; publishing is denied by Mosquitto ACL.

The broker TCP listener `mqtt-broker:1883` and its WebSocket listener `mqtt-broker:9001` are only on Docker `mqtt_bus`. Caddy alone exposes the WSS endpoint to the LAN over its local CA. MQTTX Web stores connection credentials in the browser; use a trusted device and remove the saved connection on shared devices.

Operate with `/opt/shared/compose.sh mqttx-web up -d`. The pinned image is specified in `.env.example`; the live `.env` is untracked.
