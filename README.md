# BookHub - Multi-Service Kubernetes Deployment

A complete microservices application demonstrating Kubernetes deployment with Flask backend, React frontend, and MongoDB database.

## Architecture

- **Frontend**: React application (port 80, exposed via Ingress)
- **Backend**: Flask REST API (port 5000, exposed via NodePort)
- **Database**: MongoDB (port 27017, ClusterIP service)

## Prerequisites

- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl configured
- Docker for building images
- Ingress controller installed (for Ingress resource)

## Quick Start

### 1. Build Docker Images

```bash
# Build backend image
cd backend
docker build -t bookhub-backend:latest .
cd ..

# Build frontend image
cd frontend
docker build -t bookhub-frontend:latest .
cd ..
```

### 2. Load Images to Cluster (if using minikube)

```bash
# For minikube
minikube image load bookhub-backend:latest
minikube image load bookhub-frontend:latest

# Or use minikube docker-env
eval $(minikube docker-env)
docker build -t bookhub-backend:latest ./backend
docker build -t bookhub-frontend:latest ./frontend
```

### 3. Deploy to Kubernetes

Deploy in the following order:

```bash
# Create namespace
kubectl apply -f k8s/namespace.yaml

# Deploy MongoDB Secret and ConfigMap
kubectl apply -f k8s/mongodb-secret.yaml
kubectl apply -f k8s/mongodb-configmap.yaml

# Deploy MongoDB
kubectl apply -f k8s/mongodb-deployment.yaml

# Deploy Backend
kubectl apply -f k8s/backend-deployment.yaml

# Deploy Frontend
kubectl apply -f k8s/frontend-deployment.yaml

# Deploy Ingress
kubectl apply -f k8s/ingress.yaml
```

Or deploy all at once:

```bash
kubectl apply -f k8s/
```

### 4. Verify Deployment

Check all pods are running:

```bash
kubectl get pods -n bookhub
```

Expected output:
```
NAME                       READY   STATUS    RESTARTS   AGE
backend-xxxxx             1/1     Running   0         1m
frontend-xxxxx            1/1     Running   0         1m
mongodb-xxxxx             1/1     Running   0         2m
```

Check services:

```bash
kubectl get svc -n bookhub
```

Check ingress:

```bash
kubectl get ingress -n bookhub
```

### 5. Access the Application

#### Frontend (via Ingress)

Add to `/etc/hosts` (or equivalent):
```
<INGRESS_IP> bookhub.local
```

Or get the ingress IP:
```bash
kubectl get ingress -n bookhub
```

Access at: `http://bookhub.local` (or the ingress IP)

#### Backend (via NodePort)

Get NodePort:
```bash
kubectl get svc backend-service -n bookhub
```

Access at: `http://<NODE_IP>:<NODE_PORT>/api/books`

#### Using Port Forwarding (Alternative)

```bash
# Frontend
kubectl port-forward svc/frontend-service 3000:80 -n bookhub

# Backend
kubectl port-forward svc/backend-service 5000:5000 -n bookhub
```

Access at:
- Frontend: `http://localhost:3000`
- Backend: `http://localhost:5000`

## Configuration

### MongoDB Credentials (Secret)

The MongoDB credentials are stored in `k8s/mongodb-secret.yaml`:
- Username: `bookhubadmin`
- Password: `securepassword123`
- Database: `bookhubdb`

These are base64 encoded. To update:
```bash
echo -n "your-username" | base64
# Update the secret file
```

### MongoDB Connection (ConfigMap)

Connection settings in `k8s/mongodb-configmap.yaml`:
- Host: `mongodb-service`
- Port: `27017`

## Testing Service Communication

### Test Backend Health

```bash
kubectl exec -it <backend-pod-name> -n bookhub -- curl http://localhost:5000/health
```

### Test MongoDB Connection

```bash
kubectl exec -it <mongodb-pod-name> -n bookhub -- mongosh -u bookhubadmin -p securepassword123 --authenticationDatabase admin
```

### View Logs

```bash
# Backend logs
kubectl logs -f deployment/backend -n bookhub

# Frontend logs
kubectl logs -f deployment/frontend -n bookhub

# MongoDB logs
kubectl logs -f deployment/mongodb -n bookhub
```

### Test API Endpoints

```bash
# Get books
curl http://<BACKEND_URL>/api/books

# Add book
curl -X POST http://<BACKEND_URL>/api/books \
  -H "Content-Type: application/json" \
  -d '{"title": "Kubernetes Guide", "author": "John Doe"}'
```

## Troubleshooting

### Kubernetes Cluster Not Running

**Error**: `connection refused` or `failed to download openapi`

**Solution**: Start your Kubernetes cluster:
```bash
# For minikube
minikube start

# Verify cluster is running
kubectl cluster-info
```

The updated `deploy.sh` script will automatically detect and start minikube if needed.

### Pods not starting

```bash
kubectl describe pod <pod-name> -n bookhub
kubectl logs <pod-name> -n bookhub
```

### Service not accessible

```bash
kubectl get endpoints -n bookhub
kubectl describe svc <service-name> -n bookhub
```

### MongoDB connection issues

Verify secrets and configmaps:
```bash
kubectl get secret mongodb-secret -n bookhub -o yaml
kubectl get configmap mongodb-config -n bookhub -o yaml
```

### Ingress not working (minikube)

For minikube, you need to run the tunnel command:
```bash
minikube tunnel
```

This runs in the foreground. Keep it running in a separate terminal to access services via Ingress.

## Cleanup

```bash
kubectl delete -f k8s/
kubectl delete namespace bookhub
```

## File Structure

```
k8s-microservices-demo/
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   ├── nginx.conf
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   └── public/
│       └── index.html
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── k8s/
│   ├── namespace.yaml
│   ├── mongodb-secret.yaml
│   ├── mongodb-configmap.yaml
│   ├── mongodb-deployment.yaml
│   ├── backend-deployment.yaml
│   ├── frontend-deployment.yaml
│   └── ingress.yaml
└── README.md
```

## Notes

- MongoDB uses `emptyDir` for persistence (data lost on pod restart)
- For production, use PersistentVolumeClaims
- Images are built locally; use container registry in production
- Ingress requires an ingress controller (nginx, traefik, etc.)

