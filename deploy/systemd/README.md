# Linux service deployment

This option runs the dashboard directly on a Linux host under a dedicated, unprivileged account.

1. Install Python 3.10+ and create the service account `linux-monitor`.
2. Place the repository in `/opt/linux-system-monitor`, owned by root and readable by the service account.
3. Create a virtual environment and install dependencies:

```bash
cd /opt/linux-system-monitor
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

4. Copy `linux-system-monitor.service` to `/etc/systemd/system/`.
5. Optionally create `/etc/linux-system-monitor.env` with threshold overrides.
6. Enable and start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now linux-system-monitor
sudo systemctl status linux-system-monitor
```

The service binds to all interfaces on port 5000. Put it behind a TLS reverse proxy and restrict access with your firewall before exposing it beyond a trusted network. The application has no built-in authentication.
