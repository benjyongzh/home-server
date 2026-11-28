# Homepage metrics

Read-only internal HTTP bridge for Homepage. `/bambuddy` summarizes printer state, progress, remaining time and archive print totals. `/mosquitto` returns connected clients and cumulative received and sent message counts from `$SYS` (since broker start). For multiple active printers, the widget shows one named printer’s progress and notes the number of additional active printers. No host port is published.

Bambuddy uses a scoped API key with read status only. Mosquitto uses a dedicated account limited to three `$SYS` topics. Both credentials live in untracked `secrets/` files mounted read-only. The account cannot publish MQTT messages. Homepage calls this service on the shared Docker network.

Build with `docker build -t homepage-metrics:20261128 /opt/stacks/homepage-metrics`, then deploy with `/opt/shared/compose.sh homepage-metrics up -d`.
