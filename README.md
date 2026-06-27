# my-python-hostname

A Flask web application that displays pod-level runtime information — hostname, environment, application name, and owner — containerized with Docker and deployed to Kubernetes via a Jenkins CI/CD pipeline with integrated static analysis and security scanning.

---

## Overview

This project demonstrates a complete end-to-end DevOps workflow:

- A lightweight Python Flask application served on port 5000
- Containerized using a minimal `python:3.11-slim` Docker image
- Built and published to Docker Hub via Jenkins using multi-platform `buildx`
- Scanned for code quality with SonarCloud and for vulnerabilities with Trivy
- Deployed to a Kubernetes cluster with rolling updates, health probes, and resource limits
- Runtime configuration injected via a Kubernetes ConfigMap
- Build status notifications delivered to Slack

---

## Repository Structure

```
my-python-hostname/
├── app.py               # Flask application
├── requirements.txt     # Python dependencies
├── Dockerfile           # Container image definition
├── Jenkinsfile          # CI/CD pipeline definition
├── deployment.yaml      # Kubernetes Deployment manifest
├── service.yaml         # Kubernetes Service manifest
├── ingress.yaml         # Kubernetes Ingress manifest
└── configmap.yaml       # Runtime environment configuration
```

---

## Application

The Flask app exposes a single route (`/`) that returns an HTML page showing:

| Field        | Source                        |
|--------------|-------------------------------|
| App Name     | `APPNAME` environment variable |
| Environment  | `ENV` environment variable    |
| Owner        | `OWNER` environment variable  |
| Pod Hostname | `socket.gethostname()`        |

These values are injected at runtime from a Kubernetes ConfigMap, making the application environment-agnostic.

---

## Tech Stack

| Layer              | Technology               |
|--------------------|--------------------------|
| Application        | Python 3.11, Flask       |
| Containerization   | Docker (python:3.11-slim)|
| CI/CD              | Jenkins                  |
| Code Quality       | SonarCloud               |
| Security Scanning  | Trivy                    |
| Orchestration      | Kubernetes               |
| Image Registry     | Docker Hub               |
| Notifications      | Slack (webhook)          |

---

## CI/CD Pipeline

The Jenkins pipeline runs the following stages in order:

### 1. SonarCloud Scan
Static analysis of the Python source code against the `my-python-hostname` project in the `asingh-dev2` SonarCloud organization. Requires a `sonar-token` credential configured in Jenkins.

### 2. Build and Push Docker Image
Builds a multi-platform image (`linux/amd64`) using `docker buildx` and pushes it to Docker Hub as `ankitkumarhub/my-python-hostname:<BUILD_NUMBER>`.

### 3. Security Scan (Trivy)
Scans the published image for critical, unfixed CVEs. The pipeline fails if any are found (`--exit-code 1`).

### 4. Deploy to Kubernetes
Updates the running deployment image tag using `kubectl set image` and waits for the rollout to complete within 120 seconds. Requires a `k8s` kubeconfig credential in Jenkins.

### Post-build
Sends a Slack notification with the build result (success or failure) via a configured `slack-webhook` credential.

---

## Kubernetes Configuration

### Deployment

- **Replicas:** 3
- **Image:** `ankitkumarhub/my-python-hostname`
- **Resources:**
  - Requests: 100m CPU, 128Mi memory
  - Limits: 250m CPU, 256Mi memory
- **Liveness probe:** HTTP GET `/` — starts after 15s, checks every 10s
- **Readiness probe:** HTTP GET `/` — starts after 5s, checks every 5s
- **Config:** Loaded from `hostname-config` ConfigMap

### ConfigMap

```yaml
ENV:     dev
APPNAME: myhostname
OWNER:   ankit
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- Docker
- A Kubernetes cluster with `kubectl` configured
- Jenkins with the following credentials configured:
  - `sonar-token` — SonarCloud token
  - `k8s` — kubeconfig file
  - `slack-webhook` — Slack incoming webhook URL

### Run Locally

```bash
pip install -r requirements.txt
python app.py
```

The application will be available at `http://localhost:5000`.

### Build Docker Image

```bash
docker build -t my-python-hostname:latest .
docker run -p 5000:5000 \
  -e ENV=dev \
  -e APPNAME=myhostname \
  -e OWNER=ankit \
  my-python-hostname:latest
```

### Deploy to Kubernetes

```bash
kubectl apply -f configmap.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml
```

---

## Environment Variables

| Variable  | Default          | Description                        |
|-----------|------------------|------------------------------------|
| `ENV`     | `not-set`        | Deployment environment (dev/prod)  |
| `APPNAME` | `unknown-app`    | Application name displayed in UI   |
| `OWNER`   | `unknown-owner`  | Team or individual owner           |

---

