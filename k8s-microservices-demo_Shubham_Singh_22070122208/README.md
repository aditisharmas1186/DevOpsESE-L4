# BookHub - Multi-Service Kubernetes Application

A microservices application demonstrating Kubernetes deployment with:
- **Frontend**: React/Node.js web application
- **Backend**: Node.js/Express API
- **Database**: PostgreSQL

## Architecture

```
┌─────────────┐
│  Ingress    │
└──────┬──────┘
       │
┌──────▼──────┐      ┌─────────────┐      ┌─────────────┐
│  Frontend   │─────▶│   Backend   │─────▶│  Database  │
│  Service    │      │   Service   │      │  Service   │
└─────────────┘      └─────────────┘      └─────────────┘
```

## Prerequisites

- Docker Desktop with Kubernetes enabled
- kubectl configured
- Windows 10/11

## Quick Start

1. **Deploy ConfigMaps and Secrets:**
   ```bash
   kubectl apply -f k8s/configmap.yaml
   kubectl apply -f k8s/secret.yaml
   ```

2. **Deploy Database:**
   ```bash
   kubectl apply -f k8s/database-deployment.yaml
   kubectl apply -f k8s/database-service.yaml
   ```

3. **Deploy Backend:**
   ```bash
   kubectl apply -f k8s/backend-deployment.yaml
   kubectl apply -f k8s/backend-service.yaml
   ```

4. **Deploy Frontend:**
   ```bash
   kubectl apply -f k8s/frontend-deployment.yaml
   kubectl apply -f k8s/frontend-service.yaml
   ```

5. **Deploy Ingress (optional, if ingress controller installed):**
   ```bash
   kubectl apply -f k8s/ingress.yaml
   ```

6. **Or use NodePort (alternative):**
   ```bash
   kubectl get svc frontend-service -o jsonpath='{.spec.ports[0].nodePort}'
   ```
   Then access at `http://localhost:<nodePort>`

## Verify Deployment

```bash
# Check all pods
kubectl get pods

# Check services
kubectl get svc

# Check logs
kubectl logs -f <pod-name>

# Test backend
kubectl port-forward svc/backend-service 3001:3000
curl http://localhost:3001/api/health
```

## Services Communication

- Frontend → Backend: `http://backend-service:3000`
- Backend → Database: Connection via ConfigMap/Secret values

## Access the Application

- **Via Ingress:** `http://bookhub.local` (if ingress controller configured)
- **Via NodePort:** `http://localhost:<nodePort>`

