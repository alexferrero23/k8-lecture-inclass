#!/bin/bash
set -e

# docker build -t dog-shelter-app:latest .

NAMESPACE="dog-shelter-ns"

echo "=== 1 Crear Namespace ==="
kubectl apply -f k8s/ns.yaml

echo "=== 2 Crear Secrets ==="
kubectl apply -f k8s/secrets.yaml

echo "=== 3 Crear PersistentVolumeClaim ==="
kubectl apply -f k8s/pvc.yaml

echo "=== 4 Desplegar Postgres ==="
kubectl apply -f k8s/deployment_pg.yaml

echo "=== 5 Esperando a que Postgres esté listo... ==="
kubectl rollout status deployment/postgres -n $NAMESPACE

echo "=== 6 Crear Service de Postgres ==="
kubectl apply -f k8s/service_pg.yaml

echo "=== 7 Desplegar la App FastAPI ==="
kubectl apply -f k8s/deployment_app.yaml

echo "=== 8 Esperando a que la App esté lista... ==="
kubectl rollout status deployment/dog-shelter-app -n $NAMESPACE

echo "=== 9 Crear Service de la App ==="
kubectl apply -f k8s/service_app.yaml

echo "=== 10 Configurar Horizontal Pod Autoscaler (HPA) ==="
kubectl apply -f k8s/hpa.yaml

echo "=== ✅ Despliegue completado ==="
echo "Puedes acceder a la API en http://localhost:30080 o usando port-forward:"
echo "kubectl port-forward svc/dog-shelter-app 8000:8000 -n $NAMESPACE"