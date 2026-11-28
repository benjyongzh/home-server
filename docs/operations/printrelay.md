# Printer automation stacks on this VM

Source checkout: `/home/benj_yongzh/repositories/printrelay`, commit `640c00fea964899335056e621c0f651a97fe902a`. Deployed image: `printrelay:640c00f` (`sha256:d14935ad6a6bdd5cdf7966b4d6df6ae81f46418027ae9cee0401fae35e2c44ad`). Rebuild from that source revision before recovery on a new host.

All three services follow the existing `/opt/stacks/<name>` arrangement and `/opt/shared/compose.sh` launcher:

- `/opt/stacks/mosquitto`: `eclipse-mosquitto:2.1.4-alpine`, pinned to digest `sha256:fa12172a051310efe5bcb7a6a11b77bd5faacb82cbacd7742aa758bf024fd8e4`. Authenticated internal listener `mqtt-broker:1883` on `mqtt_bus`; no host ports. Persistent broker data in `data/`.
- `/opt/stacks/bambuddy`: `ghcr.io/maziggy/bambuddy:0.2.2.2`, pinned to digest `sha256:6f1ce7b7947ac6ead3c11cc03edea754a66c9912ea8656ee67cbbf7d39c40837`. Attached to `home-server` and `mqtt_bus`; no host ports. Persistent data and logs under the stack.
- `/opt/stacks/printrelay`: source image above, attached to `home-server` and `mqtt_bus`; no host ports. SQLite under `data/`. Observe mode with mock mappings remains in force until the real printer serial and exhaust-only plug are verified.

Caddy provides `https://bambuddy.home.arpa` and `https://printrelay.home.arpa` using its local CA. Trust the exported public CA certificate at `/opt/stacks/caddy/local-root.crt` on client devices before signing in. Other Caddy routes are unchanged. `mqtt.home.arpa` is an AdGuard inventory name for the VM and has no HTTP route or reachable LAN broker port. Homepage at `homepage.home.arpa` groups the two web services under exact `3d-printing` and lists Mosquitto in `Infra`.

The Bambuddy admin password is in `/opt/stacks/bambuddy/secrets/admin_password`; its MQTT credential is in `/opt/stacks/bambuddy/mqtt-password`. The PrintRelay admin password is in `/opt/stacks/printrelay/credentials/admin_password`, with only its derived hash mounted into the app; its MQTT credential is in `/opt/stacks/printrelay/secrets/mqtt_password`. Restrict these paths and never commit them. Bambuddy auth is enabled; PrintRelay uses Basic auth over local TLS. Printer enrollment and physical output mapping remain pending.

For checks, run `/opt/shared/compose.sh <stack> config --quiet`, `ps`, or `logs --tail 100` for each stack. The source repository's `scripts/validate.sh` runs synthetic tests and Compose validation. To roll back PrintRelay, restore its prior image tag and a matching SQLite backup, then run `/opt/shared/compose.sh printrelay up -d`; do not stop the independent broker. Take SQLite backups with `python3 scripts/backup_sqlite.py /protected/backup/file.sqlite3` from the source repository. For Mosquitto persistence backup, stop only its stack before copying `data/` and the restricted config/credentials, then restart it. Never use `down -v`. A stopped controller cannot guarantee exhaust state; provide independent ventilation during maintenance.
