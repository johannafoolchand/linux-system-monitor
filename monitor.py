"""Collect CPU, memory and disk metrics for the CLI and dashboard."""
from __future__ import annotations
import argparse, json, platform, shutil, time
from datetime import datetime, timezone
import psutil

def collect_metrics() -> dict[str, float | str]:
    """Collect a normalised snapshot from the machine running this process."""
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage("/")
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "system": platform.system(), "release": platform.release(),
        "hostname": platform.node() or "localhost",
        "cpu_percent": psutil.cpu_percent(interval=0.2),
        "memory_percent": memory.percent,
        "memory_used_gb": (memory.total-memory.available)/(1024**3),
        "memory_total_gb": memory.total/(1024**3),
        "memory_available_gb": memory.available/(1024**3),
        "disk_percent": disk.used/disk.total*100 if disk.total else 0.0,
        "disk_used_gb": disk.used/(1024**3), "disk_total_gb": disk.total/(1024**3),
        "disk_free_gb": disk.free/(1024**3),
    }

def display_metrics(metrics: dict[str, float | str]) -> None:
    print("="*48); print("                 SYSTEM MONITOR"); print("="*48)
    print(f"Host            : {metrics['hostname']} ({metrics['system']} {metrics['release']})")
    print(f"CPU usage       : {metrics['cpu_percent']:.1f}%")
    print(f"RAM usage       : {metrics['memory_percent']:.1f}% ({metrics['memory_available_gb']:.2f} GB free)")
    print(f"Disk usage      : {metrics['disk_percent']:.1f}% ({metrics['disk_free_gb']:.2f} GB free)")
    print("="*48)

def main(argv: list[str] | None = None) -> None:
    parser=argparse.ArgumentParser(description="Monitor CPU, memory and disk usage.")
    parser.add_argument("--json",action="store_true",help="Output one JSON snapshot.")
    parser.add_argument("--watch",action="store_true",help="Refresh continuously until Ctrl+C.")
    parser.add_argument("--interval",type=float,default=2.0,help="Refresh interval in seconds (minimum 1).")
    args=parser.parse_args(argv)
    if args.interval<1: parser.error("--interval must be at least 1 second")
    try:
        while True:
            metrics=collect_metrics()
            if args.json: print(json.dumps(metrics),flush=True)
            else:
                if args.watch: print("\033[2J\033[H",end="")
                display_metrics(metrics)
            if not args.watch: break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__=="__main__": main()
