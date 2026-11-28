# PrintRelay deployment

Application source: `git@github.com:benjyongzh/printrelay.git`, revision `08976a9d52c8cea79d2b5e6e88badac1c702d914`; image `printrelay:08976a9`. The private `config.yaml` is observe mode with placeholder printer serial and mock drivers. The dashboard is behind Caddy HTTPS and application Basic authentication. Confirm actual hardware and exhaust-only wiring before arming. Never replace the mock mapping with an unverified outlet.

The application includes an isolated, tested Tasmota MQTT driver. Its topic and broker ACL remain unconfigured until an exhaust-only plug is installed and identified.
