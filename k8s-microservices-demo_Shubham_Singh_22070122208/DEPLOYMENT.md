# BookHub Deployment Guide

## Prerequisites

1. **Docker Desktop** with Kubernetes enabled
   - Go to Docker Desktop → Settings → Kubernetes
   - Enable Kubernetes
   - Wait for Kubernetes to start

2. **kubectl** (usually comes with Docker Desktop)
   - Verify: `kubectl version --client`

## Manual Deployment Steps

### Step 1: Create ConfigMaps and Secrets

```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f database/init-script-configmap.yaml
```

### Step 2: Build Docker Images

**Build Backend:**
```bash
cd backend
docker build -t bookhub-backend:latest .
cd ..
```

**Build Frontend:**
```bash
cd frontend
docker build -t bookhub-frontend:latest .
cd ..
```

### Step 3: Load Images into Kubernetes (Docker Desktop)

For Docker Desktop, images built locally should be accessible. However, if you encounter "ImagePullBackOff" errors, try:

**Option A: Use Docker Desktop's Kubernetes context (automatic)**
- Docker Desktop Kubernetes should automatically have access to local images
- Ensure `imagePullPolicy: IfNotPresent` in deployment files (already set)

**Option B: Load images explicitly**
If you're using WSL2 or need explicit loading:

```bash
# Export and import backend
docker save bookhub-backend:latest -o backend.tar
docker load -i backend.tar

# Export and import frontend  
docker save bookhub-frontend:latest -o frontend.tar
docker load -i frontend.tar
```

### Step 4: Deploy Database

```bash
kubectl apply -f k8s/database-deployment.yaml
kubectl apply -f k8s/database-service.yaml
```

Wait for database to be ready:
```bash
kubectl wait --for=condition=ready pod -l app=database --timeout=120s
```

### Step 5: Deploy Backend

```bash
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
```

Wait for backend:
```bash
kubectl wait --for=condition=ready pod -l app=backend --timeout=120s
```

### Step 6: Deploy Frontend

```bash
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
```

Wait for frontend:
```bash
kubectl wait --for=condition=ready pod -l app=frontend --timeout=120s
```

### Step 7: Deploy Ingress (Optional)

If you have an ingress controller installed:
```bash
kubectl apply -f k8s/ingress.yaml
```

## Quick Deploy Script (Windows PowerShell)

```powershell
.\deploy.ps1
```

## Verify Deployment

```bash
# Check all pods
kubectl get pods

# Check services
kubectl get svc

# Check all resources
kubectl get all -l app
```

Expected output:
- `database-deployment` - 1 pod Running
- `backend-deployment` - 2 pods Running
- `frontend-deployment` - 2 pods Running
- Services: database-service, backend-service, frontend-service

## Access the Application

### Option 1: NodePort (Recommended for Docker Desktop)

The frontend service is configured with NodePort 30080:
- Access at: `http://localhost:30080`

### Option 2: Port Forwarding

```bash
# Forward frontend
kubectl port-forward svc/frontend-service 8080:8080
# Access at: http://localhost:8080

# Forward backend directly (for testing)
kubectl port-forward svc/backend-service 3001:3000
# Access at: http://localhost:3001
```

### Option 3: Ingress (if ingress controller installed)

Add to hosts file (`C:\Windows\System32\drivers\etc\hosts`):
```
127.0.0.1 bookhub.local
```

Access at: `http://bookhub.local`

## Troubleshooting

### Pods not starting

```bash
# Check pod status
kubectl describe pod <pod-name>

# Check logs
kubectl logs <pod-name>

# Check events
kubectl get events --sort-by='.lastTimestamp'
```

### ImagePullBackOff Error

If you see ImagePullBackOff:
1. Ensure images are built: `docker images | grep bookhub`
2. For Docker Desktop, images should be accessible automatically
3. Verify `imagePullPolicy: IfNotPresent` in deployment files

### Database connection issues

```bash
# Check database logs
kubectl logs -l app=database

# Test database connection
kubectl exec -it <database-pod-name> -- psql -U bookhub_user -d bookhub

# Check backend logs
kubectl logs -l app=backend
```

### Service communication issues

```bash
# Test backend from a pod
kubectl run -it --rm debug --image=curlimages/curl --restart=Never -- curl http://backend-service:3000/api/health

# Test database from backend pod
kubectl exec -it <backend-pod-name> -- env | grep DB
```

## Clean Up

```bash
# Delete all resources
kubectl delete -f k8s/

# Or delete specific components
kubectl delete deployment frontend-deployment backend-deployment database-deployment
kubectl delete service frontend-service backend-service database-service
kubectl delete configmap bookhub-config database-init-script
kubectl delete secret bookhub-secret
kubectl delete ingress bookhub-ingress
```

## Testing Services Communication

### Test Backend → Database

```bash
# Check backend health (includes DB connection check)
kubectl port-forward svc/backend-service 3001:3000
curl http://localhost:3001/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "backend",
  "database": "connected",
  "timestamp": "..."
}
```

### Test Frontend → Backend

1. Open `http://localhost:30080` in browser
2. Check browser console for any errors
3. Verify books are loading
4. Try adding a new book
5. Check status indicators (should show "Healthy")

### Check Service Endpoints

```bash
# List all endpoints
kubectl get endpoints

# Verify service selects correct pods
kubectl get pods -l app=backend
kubectl get svc backend-service
```

## Architecture Overview

```
┌─────────────────────────────────────────┐
│         Kubernetes Cluster              │
│                                         │
│  ┌─────────────┐                       │
│  │  Ingress    │ (Optional)            │
│  └──────┬──────┘                        │
│         │                               │
│  ┌──────▼──────┐      ┌─────────────┐  │
│  │  Frontend   │─────▶│   Backend   │  │
│  │  Service    │      │   Service   │  │
│  │  (NodePort) │      │ (ClusterIP) │  │
│  └─────────────┘      └──────┬──────┘  │
│                              │          │
│                      ┌───────▼───────┐  │
│                      │   Database   │  │
│                      │   Service    │  │
│                      │  (ClusterIP) │  │
│                      └──────────────┘  │
│                                         │
└─────────────────────────────────────────┘
```

## Environment Variables

**ConfigMap (bookhub-config):**
- `DB_HOST`: database-service
- `DB_PORT`: 5432
- `DB_NAME`: bookhub
- `BACKEND_URL`: http://backend-service:3000

**Secret (bookhub-secret):**
- `DB_USER`: bookhub_user
- `DB_PASSWORD`: bookhub_pass_123

