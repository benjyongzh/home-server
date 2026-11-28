# PrintRelay deployment

Application source: `git@github.com:benjyongzh/printrelay.git`, revision `c032aa60a458020a213a50c34f3e18c29e7e4034`; image `printrelay:c032aa6`. The private `config.yaml` is observe mode with placeholder printer serial and mock drivers. The dashboard is behind Caddy HTTPS and application Basic authentication. Confirm actual hardware and exhaust-only wiring before arming. Never replace the mock mapping with an unverified outlet.

The application includes an isolated, tested Tasmota MQTT driver. Its topic and broker ACL remain unconfigured until an exhaust-only plug is installed and identified.
The dashboard provides authenticated WebSocket state streaming through Caddy, with polling fallback.
