# Shared MQTT broker

Private authenticated listener at `mqtt-broker:1883` on external `mqtt_bus`; no published host port or Caddy HTTP proxy. ACLs separate Bambuddy publisher, PrintRelay subscriber and broker health. Password hashes, health probe credential and broker database are private runtime files. Use `/opt/shared/compose.sh mosquitto` for targeted operations. To rotate a credential, update the protected password file and corresponding client secret, then restart or reload only this broker and reconnect that client.
