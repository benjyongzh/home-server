# Bambuddy deployment

Official image pinned in `.env.example`; live `.env` is private. Data and logs persist beside this Compose file. Both `home-server` and `mqtt_bus` are external bridges. The admin account username is `benj_yongzh` and its password is stored in the protected `secrets/admin_password` file. It was created and MQTT publishing was enabled through Bambuddy's supported API. Add the printer by confirmed LAN IP, serial and access code in the web UI; none are stored in Git. Do not configure Bambuddy's smart plug or WLED automation for PrintRelay-owned outputs.
