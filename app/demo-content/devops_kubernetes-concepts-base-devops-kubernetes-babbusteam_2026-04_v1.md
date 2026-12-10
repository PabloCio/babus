# Kubernetes — Concepts de Base et Architecture

**Domaine :** DevOps  
**Tags :** DevOps, Kubernetes  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> **Kubernetes** orchestre des conteneurs à l'échelle : déploiement, scaling, auto-réparation. L'unité de base déployable est le **Pod**.

## 1. Qu'est-ce que Kubernetes (K8s) ?

**Kubernetes** est un orchestrateur de conteneurs open-source qui automatise le déploiement, la montée en charge et la gestion des applications conteneurisées.

**Problèmes résolus :**
- Lancement automatique des conteneurs sur les nœuds disponibles
- Redémarrage automatique si un conteneur tombe
- Mise à l'échelle (scaling) selon la charge
- Déploiements sans interruption (rolling updates)
- Découverte de services et équilibrage de charge

---

## 2. Architecture d'un cluster

```
┌────────────────────────────────────────────────┐
│                CONTROL PLANE                   │
│  ┌──────────┐  ┌────────┐  ┌────────────────┐ │
│  │ API Server│  │  etcd  │  │  Scheduler     │ │
│  │ (kubectl) │  │ (state)│  │  Controller Mgr│ │
│  └──────────┘  └────────┘  └────────────────┘ │
└────────────────────────────────────────────────┘
          │              │              │
┌─────────▼──┐  ┌────────▼──┐  ┌───────▼─────┐
│  WORKER NODE│  │WORKER NODE│  │ WORKER NODE │
│  ┌────────┐ │  │ ┌───────┐ │  │ ┌─────────┐ │
│  │ kubelet│ │  │ │kubelet│ │  │ │ kubelet │ │
│  │  Pod   │ │  │ │  Pod  │ │  │ │  Pod    │ │
│  │  Pod   │ │  │ │  Pod  │ │  │ └─────────┘ │
│  └────────┘ │  │ └───────┘ │  └─────────────┘
└─────────────┘  └───────────┘
```

---

## 3. Objets Kubernetes fondamentaux

### Pod — L'unité de base

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: babbus-api
  labels:
    app: babbus
spec:
  containers:
  - name: api
    image: babbus/api:v1.0
    ports:
    - containerPort: 8000
    env:
    - name: DATABASE_URL
      valueFrom:
        secretKeyRef:
          name: babbus-secrets
          key: database-url
```

### Deployment — Gestion des réplicas

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: babbus-api
spec:
  replicas: 3           # 3 instances du pod
  selector:
    matchLabels:
      app: babbus
  template:
    metadata:
      labels:
        app: babbus
    spec:
      containers:
      - name: api
        image: babbus/api:v1.0
        resources:
          requests:
            memory: "128Mi"
            cpu: "250m"
          limits:
            memory: "256Mi"
            cpu: "500m"
```

### Service — Exposition et découverte

```yaml
apiVersion: v1
kind: Service
metadata:
  name: babbus-api-svc
spec:
  selector:
    app: babbus
  ports:
  - port: 80
    targetPort: 8000
  type: ClusterIP        # Internal | NodePort | LoadBalancer
```

---

## 4. Commandes kubectl essentielles

```bash
# Contexte et cluster
kubectl config get-contexts
kubectl config use-context minikube

# Ressources
kubectl get pods -n production
kubectl get deployments
kubectl get services
kubectl describe pod babbus-api-xxx

# Déploiement
kubectl apply -f deployment.yaml
kubectl rollout status deployment/babbus-api
kubectl rollout undo deployment/babbus-api    # rollback

# Scaling
kubectl scale deployment babbus-api --replicas=5

# Logs et debug
kubectl logs -f babbus-api-xxx
kubectl exec -it babbus-api-xxx -- bash

# Nettoyage
kubectl delete -f deployment.yaml
```

---

## 5. ConfigMap et Secrets

```yaml
# ConfigMap — configuration non sensible
apiVersion: v1
kind: ConfigMap
metadata:
  name: babbus-config
data:
  APP_ENV: "production"
  LOG_LEVEL: "info"

---
# Secret — données sensibles (base64)
apiVersion: v1
kind: Secret
metadata:
  name: babbus-secrets
type: Opaque
data:
  jwt-secret: c2VjcmV0X2ZvcnQ=   # base64 encode
  db-password: bW90ZGVwYXNzZQ==
```

---

## 6. Namespaces — Isolation logique

```bash
# Créer des environnements séparés
kubectl create namespace production
kubectl create namespace staging
kubectl create namespace development

# Déployer dans un namespace
kubectl apply -f deployment.yaml -n production

# Quota par namespace
kubectl create quota dev-quota \
  --hard=pods=10,requests.cpu=2,requests.memory=4Gi \
  -n development
```


## En un schéma

```mermaid
flowchart TD
  A[Deployment] --> B[ReplicaSet]
  B --> C[Pods · conteneurs]
  D[Service] --> C
  E[Ingress] --> D
```

> [!warning] Piège classique
> Un Pod est **éphémère** : son IP change à chaque recréation. On ne s'y connecte jamais directement, on passe par un **Service** (IP stable + load balancing).

> [!question] Révision
> - Quelle est l'unité déployable de base ? → le Pod.
> - Pourquoi un Service devant les Pods ? → IP stable et répartition de charge malgré la volatilité des Pods.

---

*Fiche Babbus — BabbusTeam — avril 2026*
