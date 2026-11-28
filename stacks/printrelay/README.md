# PrintRelay deployment

Application source: `git@github.com:benjyongzh/printrelay.git`, revision `8fb48148b73db07696a2024d76c7995f1d32a38d`; image `printrelay:8fb4814`. The private `config.yaml` is observe mode with placeholder printer serial and mock drivers. The dashboard is behind Caddy HTTPS and application Basic authentication. Confirm actual hardware and exhaust-only wiring before arming. Never replace the mock mapping with an unverified outlet.

The application includes an isolated, tested Tasmota MQTT driver. Its topic and broker ACL remain unconfigured until an exhaust-only plug is installed and identified.
The dashboard provides authenticated WebSocket state streaming through Caddy, with polling fallback.
