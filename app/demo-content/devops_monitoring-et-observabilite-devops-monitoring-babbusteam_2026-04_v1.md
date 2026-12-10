# Monitoring et Observabilité — Les 3 Piliers

**Domaine :** DevOps  
**Tags :** DevOps, Monitoring  
**Auteur :** BabbusTeam | **Date :** 2026-04 | **Version :** v1

---

> [!abstract] En bref
> L'**observabilité** permet de comprendre l'état interne d'un système via ses sorties. Trois piliers : métriques, logs, traces.

## 1. Observabilité vs Monitoring

| Concept | Définition |
|---|---|
| **Monitoring** | Surveiller des métriques prédéfinies (ce qu'on sait qui peut mal tourner) |
| **Observabilité** | Capacité à comprendre l'état interne d'un système depuis ses sorties externes |

L'observabilité répond à : *"pourquoi ça ne marche pas ?"*, pas seulement *"est-ce que ça marche ?"*

---

## 2. Les 3 Piliers (MELT)

### Métriques (Metrics)
Données numériques agrégées dans le temps.

```
CPU usage: 78% ──────────────▶
Memory: 2.1GB / 4GB ─────────▶
Requêtes/sec: 1250 ──────────▶
Latence P99: 340ms ──────────▶
Taux d'erreur: 0.3% ─────────▶
```

**Outils :** Prometheus, Grafana, Datadog, CloudWatch

### Logs (Traces textuelles)
Enregistrements horodatés des événements.

```
2026-04-14 10:23:45 INFO  [app] GET /api/fiches 200 42ms
2026-04-14 10:23:47 ERROR [auth] Token invalide: sub=unknown
2026-04-14 10:23:48 WARN  [db] Connexion lente: 890ms
```

**Outils :** ELK Stack (Elasticsearch, Logstash, Kibana), Loki + Grafana

### Traces distribuées (Traces)
Suivi d'une requête à travers plusieurs services.

```
Requête /api/search
  ├── [Gateway] 5ms
  ├── [Search Service] 120ms
  │     ├── [DB Query] 80ms
  │     └── [Cache] 5ms
  └── [Auth Service] 15ms
Total: 140ms
```

**Outils :** Jaeger, Zipkin, OpenTelemetry

---

## 3. Stack Prometheus + Grafana

### Prometheus — collecte de métriques

```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'babbus-api'
    static_configs:
      - targets: ['api:8000']
    metrics_path: '/metrics'
  
  - job_name: 'postgres'
    static_configs:
      - targets: ['postgres-exporter:9187']
```

### Métriques FastAPI (Python)

```python
from prometheus_fastapi_instrumentator import Instrumentator
from fastapi import FastAPI

app = FastAPI()
Instrumentator().instrument(app).expose(app)

# Génère automatiquement :
# http_requests_total{method, status, path}
# http_request_duration_seconds{...}
```

### Métriques custom

```python
from prometheus_client import Counter, Histogram, Gauge

# Compteur d'uploads
uploads_total = Counter(
    'babbus_uploads_total',
    'Nombre total d\'uploads',
    ['filetype']
)

# Latence de recherche
search_duration = Histogram(
    'babbus_search_duration_seconds',
    'Durée des recherches',
    buckets=[0.05, 0.1, 0.25, 0.5, 1.0]
)

# Utilisation
uploads_total.labels(filetype='pdf').inc()
with search_duration.time():
    results = perform_search(query)
```

---

## 4. Alertes avec Alertmanager

```yaml
# rules.yml
groups:
- name: babbus-alerts
  rules:
  - alert: HighErrorRate
    expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
    for: 2m
    labels:
      severity: critical
    annotations:
      summary: "Taux d'erreur élevé"
      description: "{{ $value | humanizePercentage }} d'erreurs 5xx"

  - alert: HighLatency
    expr: histogram_quantile(0.99, http_request_duration_seconds_bucket) > 2
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Latence P99 > 2 secondes"
```

---

## 5. Structured Logging (Python)

```python
import structlog
import logging

structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.stdlib.add_log_level,
        structlog.processors.JSONRenderer()
    ]
)

log = structlog.get_logger()

# Logs structurés JSON
log.info("fiche_uploadee", 
    fiche_id=42, 
    filetype="pdf",
    user_id="123",
    duration_ms=235
)

# Sortie JSON :
# {"timestamp":"2026-04-14T10:23:45Z","level":"info","event":"fiche_uploadee","fiche_id":42,...}
```

---

## 6. Golden Signals (Google SRE)

| Signal | Description | Alerte si |
|---|---|---|
| **Latence** | Temps de réponse | P99 > seuil SLA |
| **Trafic** | Requêtes/seconde | < baseline (service mort) |
| **Erreurs** | Taux d'erreurs 4xx/5xx | > 1% des requêtes |
| **Saturation** | CPU/mémoire/files | > 80% d'utilisation |


## En un schéma

```mermaid
flowchart LR
  A[Métriques · Prometheus] --> D[Observabilité]
  B[Logs · Loki] --> D
  C[Traces · Tempo/Jaeger] --> D
  D --> E[Dashboards · Grafana + alertes]
```

> [!tip] Monitoring vs observabilité
> Le monitoring répond à « est-ce que ça marche ? » (questions connues). L'observabilité répond à « pourquoi ça ne marche pas ? » (questions imprévues), grâce à des données riches.

> [!question] Révision
> - Quels sont les 3 piliers de l'observabilité ? → métriques, logs, traces.
> - Quel outil pour les dashboards ? → Grafana.

---

*Fiche Babbus — BabbusTeam — avril 2026*
