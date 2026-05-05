# Microservices Deployment Using GitOps & Kubernetes

A 3-service microservices application (Frontend, Backend API, PostgreSQL) deployed on Kubernetes with GitOps using Argo CD and GitHub Actions.

## Architecture

```
GitHub Actions (CI) → Docker Hub → K8s Manifests updated in Git
                                          ↓
                                      Argo CD (GitOps) → Kubernetes Cluster
                                                              ↓
                                              ┌─────────────────────────────┐
                                              │  frontend-service (LB)       │
                                              │  backend-service (ClusterIP) │
                                              │  postgres-service (ClusterIP)│
                                              │  prometheus + grafana         │
                                              └─────────────────────────────┘
```

## Services

| Service | Tech | Port | K8s Service Type |
|---------|------|------|-----------------|
| Frontend | Python Flask | 5000 | LoadBalancer |
| Backend API | Python Flask | 5001 | ClusterIP |
| Database | PostgreSQL 15 | 5432 | ClusterIP |
| Prometheus | Monitoring | 9090 | ClusterIP |
| Grafana | Dashboards | 3000 | ClusterIP |

## Project Structure

```
├── frontend/               # Flask frontend app
│   ├── app.py
│   ├── templates/
│   ├── Dockerfile
│   └── requirements.txt
├── backend/                # Flask REST API
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── database/
│   └── init.sql            # DB schema + seed data
├── k8s/
│   ├── namespace.yaml
│   ├── configmap.yaml      # ConfigMaps for all services
│   ├── secret.yaml         # DB credentials
│   ├── frontend/deployment.yaml
│   ├── backend/deployment.yaml
│   ├── database/deployment.yaml
│   └── monitoring/monitoring.yaml
├── argocd/
│   └── application.yaml    # Argo CD app definition
└── .github/workflows/
    └── ci.yml              # GitHub Actions CI pipeline
```

## How to Deploy

### Prerequisites
- Kubernetes cluster (EKS, Minikube, or Kind)
- kubectl configured
- Argo CD installed on cluster
- Docker Hub account

### Step 1 — Apply Kubernetes manifests
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml         # Update password first!
kubectl apply -f k8s/database/
kubectl apply -f k8s/backend/
kubectl apply -f k8s/frontend/
kubectl apply -f k8s/monitoring/
```

### Step 2 — Install Argo CD and register app
```bash
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl apply -f argocd/application.yaml
```

### Step 3 — GitHub Actions secrets
Add these to your GitHub repo secrets:
- `DOCKER_HUB_USERNAME`
- `DOCKER_HUB_TOKEN`

Now every push to `main` → builds images → updates manifests → Argo CD auto-syncs to cluster.

### Step 4 — Access services
```bash
kubectl get svc -n microservices
# Open EXTERNAL-IP of frontend-service in browser
```

## GitOps Flow

1. Developer pushes code to GitHub
2. GitHub Actions builds Docker images and pushes to Docker Hub
3. GitHub Actions updates image tags in K8s manifests
4. Argo CD detects manifest changes and syncs to cluster
5. Kubernetes rolls out new pods with zero downtime

## Key Features
- Declarative GitOps — Git is the single source of truth
- Auto-healing via Argo CD selfHeal
- Health probes on all services (liveness + readiness)
- Prometheus metrics + Grafana dashboards for observability
- Secrets managed via Kubernetes Secrets
- ConfigMaps for environment-specific configuration
- Rollback support via Git revert + Argo CD sync
