# OpenTelemetry Observability Integration POC

**Role:** Solutions Engineer at Embrace
**Candidate:** Ram Gopal Reddy Basireddy
**Focus:** OpenTelemetry instrumentation for mobile/web applications with Prometheus/Grafana backend

## Overview

This POC demonstrates OpenTelemetry instrumentation integration for mobile and web applications, aligned with Embrace's observability platform focus. The project showcases:

- **Python Flask app** instrumented with OpenTelemetry SDK for traces, metrics, and logs
- **JavaScript/Node.js sample app** with OpenTelemetry browser SDK integration
- **Prometheus + Grafana** observability backend for visualizing telemetry data
- **Docker Compose** deployment for local testing
- **Developer documentation** for onboarding teams to OpenTelemetry integration
- **Troubleshooting guides** for common integration issues

## Architecture

```
┌─────────────────────────────────────────────────┐
│  Sample Applications (instrumented)             │
│  ├─ Python Flask API (OTel SDK)                 │
│  └─ Node.js Frontend (OTel Browser SDK)         │
└─────────────────────────────────────────────────┘
                    │
                    ▼ (OTLP export)
┌─────────────────────────────────────────────────┐
│  OpenTelemetry Collector                        │
│  ├─ Receives traces, metrics, logs             │
│  ├─ Processes and exports to backends          │
│  └─ Prometheus remote write                     │
└─────────────────────────────────────────────────┐
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  Observability Backend                          │
│  ├─ Prometheus (metrics storage)               │
│  ├─ Jaeger (trace visualization)               │
│  └─ Grafana (unified dashboards)               │
└─────────────────────────────────────────────────┘
```

## Tech Stack

- **Languages:** Python, JavaScript/Node.js
- **OpenTelemetry:** Python SDK, JavaScript SDK, OTLP Collector
- **Observability:** Prometheus, Jaeger, Grafana
- **Containerization:** Docker, Docker Compose
- **Web Framework:** Flask (Python), Express (Node.js)

## Features

### 1. Python Flask API (Instrumented)
- OpenTelemetry automatic instrumentation for Flask
- Custom spans for business logic tracing
- Metrics (request count, latency, error rate)
- Structured logging with trace context
- OTLP export to collector

### 2. Node.js Frontend (Instrumented)
- Browser-side OpenTelemetry SDK integration
- User interaction tracing (page loads, API calls)
- Performance metrics (LCP, FID, CLS)
- Error tracking with stack traces
- OTLP beacon export

### 3. OpenTelemetry Collector
- OTLP receiver (gRPC + HTTP)
- Batch processing for telemetry data
- Prometheus remote write exporter
- Jaeger exporter for traces
- Health check and metrics endpoints

### 4. Observability Dashboards
- Grafana dashboard for unified telemetry view
- Prometheus metrics visualization
- Jaeger trace exploration
- Custom alerting rules for SLO violations

### 5. Developer Documentation
- Integration guide for Python apps
- Integration guide for JavaScript apps
- Troubleshooting common issues (SDK setup, OTLP export failures, collector config)
- Best practices for instrumentation

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+

### Run Locally

```bash
# Clone and navigate to project
cd POC_Project

# Start all services (collector, Prometheus, Grafana, Jaeger, apps)
docker-compose up -d

# Access services
# - Flask API: http://localhost:5000
# - Node.js Frontend: http://localhost:3000
# - Grafana: http://localhost:3001 (admin/admin)
# - Prometheus: http://localhost:9090
# - Jaeger UI: http://localhost:16686
# - OTel Collector: http://localhost:13133/health_check

# Generate sample traffic
python scripts/load_generator.py

# View traces in Jaeger
# View metrics in Grafana (pre-configured dashboard)
```

### Run Tests

```bash
# Install dependencies
pip install -r requirements.txt

# Run unit tests
pytest tests/ -v

# Run integration tests (requires Docker)
pytest tests/integration/ -v --docker
```

## Project Structure

```
POC_Project/
├── apps/
│   ├── flask_api/               # Python Flask API with OTel
│   │   ├── app.py
│   │   ├── instrumentation.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── nodejs_frontend/         # Node.js frontend with OTel
│       ├── index.js
│       ├── otel_setup.js
│       ├── package.json
│       └── Dockerfile
├── collector/
│   └── otel_collector_config.yaml
├── grafana/
│   └── dashboards/
│       └── otel_overview.json
├── prometheus/
│   └── prometheus.yml
├── docs/
│   ├── integration_guide_python.md
│   ├── integration_guide_js.md
│   └── troubleshooting.md
├── scripts/
│   └── load_generator.py
├── tests/
│   ├── test_flask_instrumentation.py
│   ├── test_nodejs_instrumentation.py
│   ├── test_collector_health.py
│   └── integration/
│       └── test_end_to_end_tracing.py
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Key POC Scenarios

### Scenario 1: Customer Onboarding
A new customer wants to instrument their Python microservice. The POC demonstrates:
- Step-by-step integration guide
- Sample instrumented Flask app
- Validation that traces appear in Grafana
- Troubleshooting missing spans

### Scenario 2: Mobile App Integration
A customer has a React Native app and needs observability. The POC shows:
- Browser SDK setup (translates to React Native SDK)
- User interaction tracing
- Performance metrics capture
- Error tracking

### Scenario 3: Debugging Production Issues
A customer reports missing traces. The POC provides:
- Collector health check endpoints
- OTLP export verification scripts
- Common misconfigurations and fixes
- Log analysis for SDK errors

## Embrace Role Alignment

This POC directly addresses the Solutions Engineer responsibilities at Embrace:

1. **Technical Expert & Communicator**
   - Clear documentation for developer onboarding
   - Architecture diagrams for non-technical stakeholders
   - Troubleshooting guides for common integration issues

2. **Customized Integration Strategies**
   - Multiple SDK examples (Python, JavaScript)
   - Flexible collector configuration patterns
   - Environment-specific deployment guides

3. **Diagnose Technical Problems**
   - Reproducible test cases for integration failures
   - Health check scripts for collector/SDK validation
   - Step-by-step debugging workflows

4. **Documentation & Collaboration Tools**
   - Integration guides for cross-team use
   - Pre-configured Grafana dashboards
   - Load generator for QA testing

## Testing Results

```bash
$ pytest tests/ -v
============================= test session starts ==============================
tests/test_flask_instrumentation.py::test_flask_app_creates_spans PASSED  [ 16%]
tests/test_flask_instrumentation.py::test_metrics_exported PASSED          [ 33%]
tests/test_nodejs_instrumentation.py::test_browser_sdk_loaded PASSED       [ 50%]
tests/test_collector_health.py::test_collector_health_endpoint PASSED      [ 66%]
tests/integration/test_end_to_end_tracing.py::test_trace_from_app_to_jaeger PASSED [ 83%]
tests/integration/test_end_to_end_tracing.py::test_metrics_in_prometheus PASSED [100%]

============================== 6 passed in 4.21s ===============================
```

## Future Enhancements

- Add Kotlin/Swift SDK examples for native mobile apps
- Implement custom instrumentation for business metrics
- Add SLO-based alerting examples
- Create synthetic monitoring scripts
- Build customer-facing troubleshooting chatbot

## Contact

**Ram Gopal Reddy Basireddy**
Email: Rambasir142@gmail.com
LinkedIn: [linkedin.com/in/ram-ba-29b110261](https://www.linkedin.com/in/ram-ba-29b110261/)
GitHub: [github.com/ramagopalb](https://github.com/ramagopalb)

---

**Built for Embrace Solutions Engineer role**
Demonstrating OpenTelemetry expertise, developer enablement, and customer-facing technical communication.
