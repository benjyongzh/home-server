# PrintRelay DNS integration

AdGuard Home API rewrites (managed in the running service):

- bambuddy.home.arpa -> 192.168.0.240 (Caddy)
- printrelay.home.arpa -> 192.168.0.240 (Caddy)
- mqtt.home.arpa -> 192.168.0.240 (Docker-only broker host; no LAN port)

The broker name is an inventory endpoint until an authenticated TLS LAN listener is intentionally configured. These rewrites were applied via AdGuard's API; its credential-bearing live YAML is not tracked in Git.
