# Self-Healing Infrastructure with Prometheus, Alertmanager & Ansible

## Project Overview

This project demonstrates automated infrastructure monitoring and self-healing using Prometheus, Alertmanager, Ansible, Docker, and a Python Flask webhook.

When the monitored Nginx service becomes unavailable, Prometheus detects the failure and generates an alert. Alertmanager forwards the alert to a Flask webhook, which triggers an Ansible playbook to restart the failed Docker container automatically.

The objective is to reduce manual intervention and demonstrate automated failure detection and service recovery.

## Architecture

```text
                 ┌─────────────────────┐
                 │   Nginx Container   │
                 │   Monitored App     │
                 └──────────┬──────────┘
                            │
                     HTTP Health Probe
                            │
                 ┌──────────▼──────────┐
                 │ Blackbox Exporter  │
                 └──────────┬──────────┘
                            │
                 ┌──────────▼──────────┐
                 │    Prometheus      │
                 │ Monitoring & Rules │
                 └──────────┬──────────┘
                            │ NginxDown Alert
                 ┌──────────▼──────────┐
                 │   Alertmanager     │
                 └──────────┬──────────┘
                            │ Webhook
                 ┌──────────▼──────────┐
                 │ Python Flask       │
                 │ Alert Webhook      │
                 └──────────┬──────────┘
                            │
                 ┌──────────▼──────────┐
                 │ Ansible Playbook   │
                 │ Recovery Automation│
                 └──────────┬──────────┘
                            │
                 ┌──────────▼──────────┐
                 │ Docker Restart     │
                 │ Nginx Recovery     │
                 └────────────────────┘
```

## Technologies Used

- Docker
- Docker Compose
- Prometheus
- Alertmanager
- Blackbox Exporter
- Grafana
- Ansible
- Python
- Flask
- Linux / Ubuntu
- YAML

## Project Structure

```text
self-healing-infrastructure/
│
├── alertmanager/
│   └── alertmanager.yml
│
├── ansible/
│   └── restart-nginx.yml
│
├── prometheus/
│   └── prometheus.yml
│
├── rules/
│   └── service-alerts.yml
│
├── webhook/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── grafana/
│
├── docker-compose.yml
└── README.md
```

## How It Works

1. Nginx runs inside a Docker container.
2. Blackbox Exporter probes the Nginx HTTP endpoint.
3. Prometheus collects probe metrics and evaluates alert rules.
4. If Nginx becomes unavailable, the `NginxDown` alert fires.
5. Alertmanager sends the alert to the Flask webhook.
6. The webhook validates the alert name and firing status.
7. The webhook executes a fixed Ansible recovery playbook.
8. Ansible restarts the monitored Docker container.
9. Prometheus detects that the service is healthy again.

## Deployment

### Prerequisites

- Ubuntu or another Linux environment
- Docker Engine
- Docker Compose
- Internet connectivity for downloading container images

### Start the Infrastructure

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd self-healing-infrastructure
```

Start the stack:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps
```

## Access Services

| Service | URL |
|---|---|
| Nginx | http://localhost:8081 |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |
| Grafana | http://localhost:3000 |

## Failure Simulation

Stop the monitored Nginx container:

```bash
docker stop monitored-nginx
```

Prometheus detects the failure using the Blackbox Exporter probe.

The `NginxDown` alert fires and Alertmanager sends the alert to the Flask webhook.

The webhook triggers the Ansible playbook, which automatically restarts the Nginx container.

Verify recovery:

```bash
docker ps --filter "name=monitored-nginx"
```

Check webhook logs:

```bash
docker logs self-healing-webhook
```

## Ansible Recovery

The Ansible playbook executes a Docker restart command against the monitored Nginx container.

```yaml
ansible.builtin.command:
  cmd: docker restart monitored-nginx
```

This demonstrates infrastructure recovery through automation rather than manual intervention.

## Testing Results

The following tests were performed successfully:

- Prometheus detects Nginx HTTP probe failure.
- `NginxDown` alert becomes firing.
- Alertmanager delivers the alert to the Flask webhook.
- Flask webhook triggers the Ansible playbook.
- Ansible restarts the Docker Nginx container.
- Recovery completes successfully with `failed=0`.
- Real monitoring-triggered automatic recovery was verified.

## Security Considerations

This project is intended as a controlled learning and demonstration environment.

The webhook container has access to the Docker socket to restart the monitored container. Docker socket access provides powerful control over the Docker host and should be restricted in production environments.

The Flask development server is used for this prototype. A production deployment should use a production WSGI server, authentication, request validation, and additional security controls.

## Learning Outcomes

- Infrastructure monitoring with Prometheus
- Alerting and notification using Alertmanager
- HTTP health monitoring with Blackbox Exporter
- Automated service recovery using Ansible
- Container orchestration using Docker Compose
- Python webhook integration
- Linux troubleshooting and infrastructure automation
- Monitoring-driven self-healing architecture

## Author

**Akhil KK**

DevOps Engineer | Infrastructure Automation | CI/CD | Docker | Kubernetes | AWS
