#!/bin/bash

# BookHub Deployment Script

set -e

echo "🚀 Starting BookHub Deployment..."

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl is not installed. Please install it first."
    exit 1
fi

# Check if docker is available
if ! command -v docker &> /dev/null; then
    echo "❌ docker is not installed. Please install it first."
    exit 1
fi

# Check and start minikube if needed
if command -v minikube &> /dev/null; then
    if ! minikube status &> /dev/null || ! kubectl cluster-info &> /dev/null; then
        echo "⚠️  Kubernetes cluster is not running."
        echo "🚀 Starting minikube..."
        minikube start
        echo "✅ Minikube started successfully!"
    else
        echo "✅ Kubernetes cluster is running"
    fi
fi

# Verify cluster connectivity
if ! kubectl cluster-info &> /dev/null; then
    echo "❌ Cannot connect to Kubernetes cluster."
    echo "   Please ensure your cluster is running:"
    echo "   - For minikube: minikube start"
    echo "   - Or configure kubectl to point to your cluster"
    exit 1
fi

echo "📦 Building Docker images..."

# Build backend
echo "Building backend image..."
cd backend
docker build -t bookhub-backend:latest .
cd ..

# Build frontend
echo "Building frontend image..."
cd frontend
docker build -t bookhub-frontend:latest .
cd ..

# Check if minikube is running (for local clusters)
if command -v minikube &> /dev/null && minikube status &> /dev/null; then
    echo "📥 Loading images into minikube..."
    minikube image load bookhub-backend:latest || echo "⚠️  Could not load backend image (may already exist)"
    minikube image load bookhub-frontend:latest || echo "⚠️  Could not load frontend image (may already exist)"
    
    # Enable ingress addon for minikube
    echo "🔧 Enabling ingress addon for minikube..."
    minikube addons enable ingress || echo "⚠️  Ingress addon may already be enabled"
fi

echo "☸️  Deploying to Kubernetes..."

# Create namespace first
kubectl apply -f k8s/namespace.yaml

# Wait a moment for namespace creation
sleep 2

# Deploy all resources
kubectl apply -f k8s/mongodb-secret.yaml
kubectl apply -f k8s/mongodb-configmap.yaml
kubectl apply -f k8s/mongodb-deployment.yaml

echo "⏳ Waiting for MongoDB to be ready..."
kubectl wait --for=condition=ready pod -l app=mongodb -n bookhub --timeout=120s || true

kubectl apply -f k8s/backend-deployment.yaml

echo "⏳ Waiting for Backend to be ready..."
kubectl wait --for=condition=ready pod -l app=backend -n bookhub --timeout=120s || true

kubectl apply -f k8s/frontend-deployment.yaml

echo "⏳ Waiting for Frontend to be ready..."
kubectl wait --for=condition=ready pod -l app=frontend -n bookhub --timeout=120s || true

kubectl apply -f k8s/ingress.yaml

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Checking deployment status..."
kubectl get pods -n bookhub
echo ""
kubectl get svc -n bookhub
echo ""
kubectl get ingress -n bookhub || echo "Ingress may require additional setup"

echo ""
echo "🔍 To view logs:"
echo "  kubectl logs -f deployment/backend -n bookhub"
echo "  kubectl logs -f deployment/frontend -n bookhub"
echo "  kubectl logs -f deployment/mongodb -n bookhub"

