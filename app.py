"""Local web dashboard for Linux System Monitor."""
from __future__ import annotations
import os
from collections import deque
from threading import Lock
from flask import Flask, jsonify, render_template
from monitor import collect_metrics

app=Flask(__name__)
HISTORY_LIMIT=120
CPU_WARNING=float(os.getenv("CPU_WARNING","80"))
MEMORY_WARNING=float(os.getenv("MEMORY_WARNING","85"))
DISK_WARNING=float(os.getenv("DISK_WARNING","90"))
_history: deque[dict]=deque(maxlen=HISTORY_LIMIT)
_lock=Lock()

def metric_status(value: float, threshold: float) -> str:
    if value>=threshold: return "critical"
    if value>=threshold*0.8: return "warning"
    return "healthy"

@app.get("/")
def dashboard(): return render_template("dashboard.html")

@app.get("/api/metrics")
def metrics():
    snapshot=collect_metrics()
    snapshot["alerts"]={
        "cpu":metric_status(float(snapshot["cpu_percent"]),CPU_WARNING),
        "memory":metric_status(float(snapshot["memory_percent"]),MEMORY_WARNING),
        "disk":metric_status(float(snapshot["disk_percent"]),DISK_WARNING),
    }
    with _lock:
        _history.append(snapshot)
        history=list(_history)
    return jsonify({"current":snapshot,"history":history,"thresholds":{
        "cpu":CPU_WARNING,"memory":MEMORY_WARNING,"disk":DISK_WARNING}})

@app.get("/health")
def health(): return jsonify({"status":"ok","service":"linux-system-monitor"})

if __name__=="__main__":
    app.run(host="127.0.0.1",port=int(os.getenv("PORT","5000")),debug=False)
