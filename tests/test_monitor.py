"""Tests for metric collection and the local dashboard."""
import unittest
from unittest.mock import patch
import app as dashboard_app
import monitor

class MonitorTests(unittest.TestCase):
    @patch("monitor.psutil.cpu_percent",return_value=12.5)
    @patch("monitor.psutil.virtual_memory")
    @patch("monitor.shutil.disk_usage")
    def test_collect_metrics(self,disk_usage,virtual_memory,_cpu):
        virtual_memory.return_value=type("Memory",(),{"percent":40.0,"available":2*1024**3,"total":8*1024**3})()
        disk_usage.return_value=type("Disk",(),{"total":100*1024**3,"used":25*1024**3,"free":75*1024**3})()
        metrics=monitor.collect_metrics()
        self.assertEqual(metrics["cpu_percent"],12.5)
        self.assertEqual(metrics["memory_percent"],40.0)
        self.assertEqual(metrics["disk_percent"],25.0)
        self.assertIn("timestamp",metrics)
    def test_metric_status(self):
        self.assertEqual(dashboard_app.metric_status(20,80),"healthy")
        self.assertEqual(dashboard_app.metric_status(70,80),"warning")
        self.assertEqual(dashboard_app.metric_status(80,80),"critical")

class DashboardTests(unittest.TestCase):
    def setUp(self):
        dashboard_app.app.config["TESTING"]=True
        dashboard_app._history.clear()
        self.client=dashboard_app.app.test_client()
    def test_dashboard_page(self):
        response=self.client.get("/")
        self.assertEqual(response.status_code,200)
        self.assertIn(b"System",response.data)
    @patch("app.collect_metrics",return_value={"timestamp":"2026-01-01T00:00:00+00:00","hostname":"test-host","system":"Linux","release":"test","cpu_percent":10.0,"memory_percent":20.0,"memory_used_gb":1.0,"memory_total_gb":8.0,"memory_available_gb":7.0,"disk_percent":30.0,"disk_used_gb":30.0,"disk_total_gb":100.0,"disk_free_gb":70.0})
    def test_metrics_api(self,_metrics):
        response=self.client.get("/api/metrics")
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.get_json()["current"]["alerts"]["cpu"],"healthy")
        self.assertEqual(len(response.get_json()["history"]),1)
    def test_health_endpoint(self):
        self.assertEqual(self.client.get("/health").get_json()["status"],"ok")

if __name__=="__main__": unittest.main()
