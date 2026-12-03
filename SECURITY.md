# Security policy

## Supported deployment

The project is intended for local use or deployment on a trusted private network. The dashboard currently has no authentication or authorization layer. Do not expose it directly to the public internet.

## Reporting a vulnerability

Please do not publish exploit details in a public issue. Contact the repository owner privately through the GitHub profile and include:
- affected version or commit;
- impact and conditions required to reproduce;
- a minimal reproduction, if safe to provide.

## Runtime hardening

The Docker Compose and Kubernetes examples run as a non-root user, drop Linux capabilities, prevent privilege escalation and use a read-only root filesystem. Keep the host, container runtime and dependencies updated.
