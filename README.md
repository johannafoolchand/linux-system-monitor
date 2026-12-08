# Linux System Monitor

> Local Python monitoring tool and dashboard for CPU, memory and disk usage, with CLI output, JSON snapshots, rolling history and configurable alert thresholds.

**Project overview:** https://linux-system-monitor-five.vercel.app  
**Source code:** https://github.com/johannafoolchand/linux-system-monitor

![Python](https://img.shields.io/badge/Python-3.10%2B-9B7EDB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-local%20dashboard-C58BEA?style=flat-square&logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-container-9B7EDB?style=flat-square&logo=docker&logoColor=white)
[![Tests](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml)

## Overview

The monitor reads metrics from the computer where the Python process runs. It offers two interfaces:

- **Web dashboard:** local Flask dashboard with CPU, memory and disk indicators, a rolling history chart and alert states.
- **CLI:** one-shot terminal output, JSON snapshots or continuous refresh.

The dashboard keeps up to 120 samples in memory. The default alert thresholds are CPU 80%, RAM 85% and disk 90%.

## Dashboard preview

The Vercel page is a static project presentation, not the live monitoring service. It cannot inspect a visitor's computer. Run the application locally or deploy the container to infrastructure you control.

## Run locally

Requirements: Python 3.10 or newer.

```bash
git clone https://github.com/johannafoolchand/linux-system-monitor.git
cd linux-system-monitor
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The API is available at `/api/metrics`; the health endpoint is `/health`.

## CLI

```bash
# Human-readable snapshot
python monitor.py

# JSON snapshot
python monitor.py --json

# Refresh continuously
python monitor.py --watch --interval 5
```

### Example JSON output

Values below are illustrative; actual metrics depend on the host running the command.

```json
{
  "timestamp": "2026-12-08T10:00:00+00:00",
  "system": "Linux",
  "release": "6.x",
  "hostname": "lab-host",
  "cpu_percent": 12.5,
  "memory_percent": 48.2,
  "memory_used_gb": 7.7,
  "memory_total_gb": 16.0,
  "memory_available_gb": 8.3,
  "disk_percent": 61.4,
  "disk_used_gb": 122.8,
  "disk_total_gb": 200.0,
  "disk_free_gb": 77.2
}
```

## Configure alert thresholds

```bash
CPU_WARNING=75 MEMORY_WARNING=80 DISK_WARNING=88 python app.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

The test suite covers metric collection, threshold classification, dashboard rendering, API responses and the health endpoint.

## DevOps delivery and deployment

- **Docker:** Python container with a non-root runtime user and health check.
- **Docker Compose:** local launch with a read-only root filesystem, dropped capabilities and no-new-privileges.
- **Kubernetes:** Deployment and Service manifests with probes, resource requests/limits and restricted security contexts.
- **Helm:** reusable chart with configurable image, replicas, resources and alert thresholds.
- **systemd:** service unit and deployment guide for a Linux host.
- **CI:** GitHub Actions runs tests, builds the container and scans it with Trivy.

### Docker Compose

```bash
docker compose up --build
```

Open http://localhost:5000.

### Kubernetes

```bash
docker build -t linux-system-monitor:latest .
kubectl apply -f k8s/deployment.yaml
kubectl port-forward svc/linux-system-monitor 8080:80
```

For a remote cluster, push the image to a registry reachable by the cluster and update the image reference in the manifest.

### Helm

```bash
helm upgrade --install nightwatch ./helm/linux-system-monitor
kubectl port-forward svc/nightwatch 8080:80
```

### Linux systemd service

See [the systemd deployment guide](deploy/systemd/README.md).

**Security note:** the dashboard has no built-in authentication. Keep it on a trusted network or put it behind an authenticated TLS reverse proxy before sharing access.

## Architecture

```mermaid
flowchart TD
    A[CLI or browser dashboard] --> B[Python monitor / Flask API]
    B --> C[psutil]
    C --> D[CPU / RAM / Disk metrics]
    D --> E[JSON snapshot]
    E --> F[CLI output or dashboard]
    E --> G[Rolling history and threshold evaluation]
```

## What this project demonstrates

Linux metrics collection, Python, Flask, REST-style JSON endpoints, unit testing, Docker, Kubernetes, Helm, systemd and GitHub Actions CI.
