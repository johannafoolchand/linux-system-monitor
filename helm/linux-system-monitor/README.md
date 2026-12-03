# Helm chart — Linux System Monitor

Install the chart into a Kubernetes cluster:

```bash
helm upgrade --install nightwatch ./helm/linux-system-monitor \
  --set image.repository=YOUR_REGISTRY/linux-system-monitor \
  --set image.tag=YOUR_TAG
kubectl port-forward svc/nightwatch 8080:80
```

Open http://127.0.0.1:8080. The chart enables non-root execution, a read-only root filesystem, dropped Linux capabilities, resource limits and HTTP health probes.

Override alert thresholds with `--set thresholds.cpu=75 --set thresholds.memory=80 --set thresholds.disk=88`.
