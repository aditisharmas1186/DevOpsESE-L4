# 🚀 Kubernetes Basic Deployment – Newsfeed App

This project contains a simple Kubernetes Deployment and Service configuration for the `newsfeed-app`.

## 📁 Files Included

| File | Description |
|------|--------------|
| `deployment.yaml` | Creates a Deployment with 2 replicas of `newsfeed-app` |
|`style,css`|
|`index.html`|
|`Dockerfile`|
| `service.yaml` | Exposes the app using NodePort `30007` |

---

## ✅ Steps to Apply on Kubernetes

### 1️⃣ Apply Deployment & Service

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
