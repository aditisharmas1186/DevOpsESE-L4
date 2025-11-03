#!/bin/bash

# BookHub Verification Script

echo "🔍 Verifying BookHub Deployment..."
echo ""

# Check namespace
echo "📋 Namespace:"
kubectl get namespace bookhub 2>/dev/null && echo "✅ Namespace exists" || echo "❌ Namespace not found"
echo ""

# Check secrets
echo "🔐 Secrets:"
kubectl get secret mongodb-secret -n bookhub 2>/dev/null && echo "✅ MongoDB Secret exists" || echo "❌ MongoDB Secret not found"
echo ""

# Check configmaps
echo "📝 ConfigMaps:"
kubectl get configmap mongodb-config -n bookhub 2>/dev/null && echo "✅ MongoDB ConfigMap exists" || echo "❌ MongoDB ConfigMap not found"
echo ""

# Check pods
echo "🔄 Pods Status:"
kubectl get pods -n bookhub
echo ""

# Check services
echo "🌐 Services:"
kubectl get svc -n bookhub
echo ""

# Check ingress
echo "🔗 Ingress:"
kubectl get ingress -n bookhub 2>/dev/null && echo "" || echo "❌ Ingress not found or not ready"
echo ""

# Test backend health
echo "💚 Testing Backend Health:"
BACKEND_POD=$(kubectl get pods -n bookhub -l app=backend -o jsonpath='{.items[0].metadata.name}' 2>/dev/null)
if [ -n "$BACKEND_POD" ]; then
    kubectl exec -n bookhub $BACKEND_POD -- curl -s http://localhost:5000/health 2>/dev/null && echo "✅ Backend is healthy" || echo "⚠️  Backend health check failed"
else
    echo "⚠️  Backend pod not found"
fi
echo ""

# Get NodePort for backend
echo "🔌 Backend NodePort:"
NODE_PORT=$(kubectl get svc backend-service -n bookhub -o jsonpath='{.spec.ports[0].nodePort}' 2>/dev/null)
if [ -n "$NODE_PORT" ]; then
    echo "   NodePort: $NODE_PORT"
    echo "   Access: http://<NODE_IP>:$NODE_PORT/api/books"
else
    echo "   ⚠️  NodePort not found"
fi
echo ""

# Get Ingress info
echo "🌍 Ingress Information:"
INGRESS_IP=$(kubectl get ingress bookhub-ingress -n bookhub -o jsonpath='{.status.loadBalancer.ingress[0].ip}' 2>/dev/null)
INGRESS_HOST=$(kubectl get ingress bookhub-ingress -n bookhub -o jsonpath='{.spec.rules[0].host}' 2>/dev/null)
if [ -n "$INGRESS_IP" ]; then
    echo "   IP: $INGRESS_IP"
    echo "   Host: $INGRESS_HOST"
    echo "   Access: http://$INGRESS_HOST or http://$INGRESS_IP"
elif [ -n "$INGRESS_HOST" ]; then
    echo "   Host: $INGRESS_HOST"
    echo "   (Add to /etc/hosts if using local domain)"
else
    echo "   ⚠️  Ingress not configured"
fi
echo ""

echo "✅ Verification complete!"
echo ""
echo "📚 Next steps:"
echo "   1. Access frontend via Ingress: http://$INGRESS_HOST (or configured IP)"
echo "   2. Access backend via NodePort: http://<NODE_IP>:$NODE_PORT"
echo "   3. View logs: kubectl logs -f deployment/<service> -n bookhub"

