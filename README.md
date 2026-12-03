# Linux System Monitor

> Local Python monitoring dashboard for CPU, RAM and disk usage, with a CLI mode, rolling history and configurable alert thresholds.

**Live project overview:** https://linux-system-monitor-13liyz7vl-foolchandjohanna-7482.vercel.app · **Source:** https://github.com/johannafoolchand/linux-system-monitor

![Python](https://img.shields.io/badge/Python-3.10%2B-9B8AC4?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-local%20dashboard-C9A7C8?style=flat-square&logo=flask&logoColor=white)
![psutil](https://img.shields.io/badge/psutil-system%20metrics-9B8AC4?style=flat-square)
[![Tests](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml)

## What it does

The monitor reads metrics from the computer where the Python process runs. It includes two ways to use it:

- **Web dashboard:** local Flask app with live CPU, memory and storage cards, a rolling 120-sample history chart, host information and alert states.
- **CLI:** one-shot snapshots, JSON output or continuous terminal refresh.

The dashboard refreshes every two seconds. Alert thresholds default to CPU 80%, RAM 85% and disk 90%. A warning is shown at 80% of the configured threshold; critical status begins at the threshold.

## Dashboard preview

The hosted Vercel page is a project overview, not the live monitoring service. The dashboard reads metrics from the machine running the Python process; it cannot inspect a visitor's private computer from a static website. Run it locally or deploy the container to infrastructure you control.

## Run the local dashboard

Requirements: Python 3.10+.

```bash
git clone https://github.com/johannafoolchand/linux-system-monitor.git
cd linux-system-monitor
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser. This command uses Flask's development server. The API is available at `/api/metrics` and the health check at `/health`. Stop the server with `Ctrl+C`.

### Configure alert thresholds

Set environment variables before starting the app:

```bash
CPU_WARNING=75 MEMORY_WARNING=80 DISK_WARNING=88 python app.py
```

On Windows PowerShell, set each variable with `$env:CPU_WARNING="75"` before running `python app.py`.

## CLI usage

One snapshot:

```bash
python monitor.py
```

JSON output:

```bash
python monitor.py --json
```

Continuous terminal monitoring:

```bash
python monitor.py --watch
python monitor.py --watch --interval 5
```

The minimum refresh interval is one second. Stop continuous mode with `Ctrl+C`.

## API response

`GET /api/metrics` returns the latest system snapshot, the in-memory history (up to 120 samples), alert states and configured thresholds. History resets when the local app restarts; no metrics are sent to a third-party service.

## Tests

```bash
python -m unittest discover -s tests -v
```

Tests cover metric collection, threshold classification, dashboard rendering, API response and health endpoint. GitHub Actions runs the suite on Python 3.10, 3.11 and 3.12.

## Architecture

```mermaid
flowchart TD
    A[Browser dashboard] -->|poll every 2 seconds| B[Flask API]
    B --> C[psutil and system calls]
    C --> D[CPU / RAM / Disk]
    D --> E[Rolling history]
    D --> F[Threshold evaluation]
    E --> G[JSON response]
    F --> G
    G --> A
    H[CLI] --> C
```

## Project structure

```text
.
├── app.py
├── monitor.py
├── requirements.txt
├── templates/dashboard.html
├── static/dashboard.css
├── static/dashboard.js
├── tests/test_monitor.py
├── index.html
├── styles.css
└── .github/workflows/tests.yml
```

## Next improvements

- [ ] Persist history to SQLite between restarts
- [ ] Add process-level CPU and memory breakdown
- [ ] Add multi-host monitoring through a secured agent
- [ ] Add optional notifications (email or webhook)

---

Made by [Johanna Foolchand](https://github.com/johannafoolchand).


## DevOps deployment lab

This repository also demonstrates a container-to-Kubernetes delivery path:

- **Docker:** small Python image, non-root runtime user, dependency check and container health check.
- **Docker Compose:** local launch with a read-only root filesystem, dropped capabilities and no-new-privileges.
- **Kubernetes:** Deployment and ClusterIP Service with readiness/liveness probes, resource requests/limits and restricted pod/container security contexts.
- **Helm:** reusable chart with configurable image, replicas, resources and alert thresholds.
- **CI:** GitHub Actions runs the unit suite, builds the image and scans it with Trivy for HIGH/CRITICAL vulnerabilities.

### Run with Docker Compose

```bash
docker compose up --build
```

Open **http://localhost:5000**. The container uses Gunicorn, a production WSGI server. Stop with `docker compose down`.

### Deploy to Kubernetes

Build the image and make it available to your cluster:

```bash
docker build -t linux-system-monitor:latest .
kubectl apply -f k8s/deployment.yaml
kubectl port-forward svc/linux-system-monitor 8080:80
```

Open **http://localhost:8080**. For a remote cluster, push the image to a registry accessible by the cluster and update the image reference in `k8s/deployment.yaml`.

### Deploy with Helm

```bash
helm upgrade --install nightwatch ./helm/linux-system-monitor
kubectl port-forward svc/nightwatch 8080:80
```

The sample Kubernetes manifests use the local image name by default. A real cluster needs an image in a registry reachable by its nodes. No registry credentials or cloud account are committed to this repository.


## Linux host service

A hardened systemd unit is available in `deploy/systemd/`. Follow its [deployment guide](deploy/systemd/README.md) to run the dashboard under a dedicated service account with Gunicorn. The app has no built-in authentication: keep it on a trusted network, or place it behind an authenticated TLS reverse proxy before sharing access.

## Useful commands

```bash
make install
make test
make run
make docker-build
make docker-up
make docker-down
```
