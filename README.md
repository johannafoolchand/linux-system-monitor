# Linux System Monitor

> A lightweight Python CLI to inspect CPU, memory and disk usage from your terminal.

<sub><b>Project page:</b> <a href="https://linux-system-monitor-foolchandjohanna-7482.vercel.app">Live project overview</a> · <b>Source code:</b> <a href="https://github.com/johannafoolchand/linux-system-monitor">GitHub repository</a></sub>

![Python](https://img.shields.io/badge/Python-3.10%2B-9B8AC4?style=flat-square&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS-C9A7C8?style=flat-square)
[![Tests](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/johannafoolchand/linux-system-monitor/actions/workflows/tests.yml)

A small systems-monitoring project built to practise Python, Linux fundamentals, dependency management and CI automation. The online page presents the project; actual system metrics are collected locally by the CLI on the machine where the script runs.

## Features

- CPU usage percentage
- RAM usage and available memory
- Disk usage and free space for the root filesystem
- Human-readable output in the terminal
- JSON output for scripts and automation
- Automated tests and GitHub Actions checks

## Architecture

The script collects a one-time snapshot, normalises the values in a dictionary, then formats the result for terminal output or JSON.

```mermaid
flowchart TD
    A["User runs monitor.py"] --> B["main()"]
    B --> C["collect_metrics()"]
    C --> D["psutil: CPU and RAM"]
    C --> E["shutil: disk usage"]
    C --> F["platform: OS details"]
    D --> G["Metrics dictionary"]
    E --> G
    F --> G
    G --> H["display_metrics() or JSON"]
    H --> I["Terminal output"]
```

## Requirements

- Python 3.10 or newer
- Linux or macOS
- `psutil`

## Installation

```bash
git clone https://github.com/johannafoolchand/linux-system-monitor.git
cd linux-system-monitor
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

Human-readable report:

```bash
python monitor.py
```

Machine-readable JSON:

```bash
python monitor.py --json
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
linux-system-monitor/
├── .github/workflows/tests.yml
├── tests/test_monitor.py
├── index.html
├── styles.css
├── favicon.svg
├── monitor.py
├── requirements.txt
└── README.md
```

## What I practised

- Collecting system metrics with Python and `psutil`
- Working with CPU, memory and disk information
- Organising code into reusable functions
- Writing unit tests with mocks
- Automating checks with GitHub Actions
- Publishing a responsive project page with Vercel

## Roadmap

- [ ] Add a continuous refresh mode
- [ ] Add configurable warning thresholds
- [x] Export metrics to JSON
- [ ] Package the tool for easier installation

---

Made with care by [Johanna Foolchand](https://github.com/johannafoolchand).
