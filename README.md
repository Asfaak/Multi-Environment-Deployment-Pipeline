# Multi-Environment CI/CD Pipeline

![CI/CD Workflow Status](https://github.com/Asfaak/Multi-Environment-Deployment-Pipeline/actions/workflows/deploy.yml/badge.svg)

A production-grade sample project demonstrating **Multi-Environment Deployment** with GitHub Actions, Docker, Pytest, and optional Kubernetes/Helm configuration.

---

## 📁 Project Structure

```text
multi-env-pipeline/
├── src/
│   └── app.py               # Flask application with / and /health endpoints
├── tests/
│   └── test_app.py          # Pytest suite
├── config/
│   ├── dev.env              # Environment config for Dev
│   ├── staging.env          # Environment config for Staging
│   └── prod.env             # Environment config for Production
├── helm/                    # Kubernetes Helm Chart per-environment
│   └── multi-env-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       ├── values-dev.yaml
│       ├── values-staging.yaml
│       └── values-prod.yaml
├── Dockerfile               # Container spec (Python 3.12-slim)
├── requirements.txt         # Dependencies
├── .github/
│   └── workflows/
│       └── deploy.yml       # GitHub Actions Multi-Env pipeline
└── README.md
```

---

## 🚀 Environment Setup on GitHub

Go to **Repo → Settings → Environments** and configure three environments:

| Environment | Protection Rule | Deployment Trigger |
| :--- | :--- | :--- |
| `dev` | None — Auto-deploys | Push to `develop` branch |
| `staging` | None — Auto-deploys | Push to `main` branch |
| `production` | ✅ **Required Reviewers** (Add yourself/team) | Successful `staging` deploy on `main` branch |

### Environment Secrets & Variables
Set the following secrets in GitHub (**Settings → Secrets and variables → Actions**):
- `DOCKERHUB_USERNAME`: Your Docker Hub username
- `DOCKERHUB_TOKEN`: Docker Hub Personal Access Token (PAT)

---

## 🌿 Branching Strategy & Workflow

```text
feature/* ──(PR)──> develop (Auto-deploy to Dev)
                      │
                   (Merge)
                      ▼
                    main ──> Auto-deploy to Staging ──> [Manual Approval Gate] ──> Deploy to Production
```

### 1. Initialize Repository & Branches
```bash
git init
git checkout -b develop
git add .
git commit -m "feat: initial multi-environment setup"
git remote add origin https://github.com/Asfaak/Multi-Environment-Deployment-Pipeline.git
git push -u origin develop

# Create main branch
git checkout -b main
git push -u origin main
```

---

## 🧪 Local Testing

### Run locally with Python:
```bash
python -m venv venv
# On Windows: venv\Scripts\activate
# On Linux/macOS: source venv/bin/activate

pip install -r requirements.txt
python src/app.py
```

### Run Tests:
```bash
pytest tests/
```

### Run with Docker:
```bash
docker build -t multi-env-app .
docker run -p 5000:5000 --env-file config/dev.env multi-env-app
curl http://localhost:5000/health
```

---

## ⚓ Helm & Kubernetes Deployments (Advanced Option)

Deploy per environment using Helm:
```bash
# Dev environment deployment
helm upgrade --install dev-app ./helm/multi-env-app -f ./helm/multi-env-app/values-dev.yaml

# Production environment deployment
helm upgrade --install prod-app ./helm/multi-env-app -f ./helm/multi-env-app/values-prod.yaml
```
