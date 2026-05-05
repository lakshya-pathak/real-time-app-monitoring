# 🚀 Real-Time Application Monitoring & Observability Platform

A production-style observability platform to **monitor, visualize, and alert on application performance in real time** using modern DevOps tools.

---

## 📌 Project Overview

This project demonstrates how to build a **complete monitoring stack** for a containerized application.

It includes:

* 📊 **Metrics Monitoring** using Prometheus
* 📈 **Visualization Dashboards** using Grafana
* 🚨 **Alerting System** using Alertmanager
* 🧠 **System Metrics (CPU/Memory)** using cAdvisor
* ⚡ **FastAPI Application** with real-time metrics

---

## 🏗️ Architecture

```text
User → FastAPI App → Prometheus → Grafana

Metrics:
FastAPI (/metrics) → Prometheus

System Metrics:
cAdvisor → Prometheus

Visualization:
Prometheus → Grafana

Alerting:
Prometheus → Alertmanager
```

---

## ⚙️ Tech Stack

| Component          | Tool                    |
| ------------------ | ----------------------- |
| Backend App        | FastAPI                 |
| Metrics Collection | Prometheus              |
| Visualization      | Grafana                 |
| Alerting           | Alertmanager            |
| Container Metrics  | cAdvisor                |
| Containerization   | Docker & Docker Compose |

---

## 📁 Project Structure

```text
real-time-app-monitoring/
│
├── app/                         # FastAPI application
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── monitoring/
│   ├── prometheus/
│   │   ├── prometheus.yml
│   │   └── alert-rules.yml
│   │
│   ├── grafana/
│   │   ├── dashboards/
│   │   └── provisioning/
│   │
│   └── alertmanager/
│       └── alertmanager.yml
│
├── docker-compose.yml
├── README.md
└── screenshots/
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/lakshya-pathak/real-time-app-monitoring.git
cd real-time-app-monitoring
```

---

### 2️⃣ Start the stack

```bash
docker compose up --build
```

---

## 🌐 Access Services

| Service      | URL                        |
| ------------ | -------------------------- |
| FastAPI App  | http://localhost:8000      |
| API Docs     | http://localhost:8000/docs |
| Prometheus   | http://localhost:9090      |
| Grafana      | http://localhost:3000      |
| Alertmanager | http://localhost:9093      |
| cAdvisor     | http://localhost:8080      |

---

## 🔐 Grafana Login

```text
Username: admin
Password: admin
```

---

## 📊 Key Metrics Visualized

* Requests per second
* Error rate (5xx responses)
* API latency (p95)
* CPU usage
* Memory usage

---

## 🧪 Test Endpoints

Generate traffic and simulate failures:

```bash
curl http://localhost:8000/
curl http://localhost:8000/slow
curl http://localhost:8000/error
```

---

## 🚨 Alerts Configured

* High error rate
* High CPU usage
* Application downtime

---

## 📸 Screenshots

![Grafana Dashboards](docs/grafana_dashboard.png)

---

## 🧠 Key Learnings

* Built a **real-time monitoring system** using Prometheus
* Implemented **custom metrics exposure** in FastAPI
* Designed **Grafana dashboards for observability**
* Configured **Alertmanager for proactive alerting**
* Monitored **container-level CPU & memory metrics**

---

## 🚀 Future Enhancements

* 🔹 Add ELK Stack (log monitoring)
* 🔹 Deploy to Kubernetes (EKS/Minikube)
* 🔹 Add CI/CD pipeline (GitHub Actions)
* 🔹 Integrate Slack/Email alerts
* 🔹 Add distributed tracing (Jaeger/OpenTelemetry)

---

## 💼 Resume Highlight

> Built a production-grade observability platform using Prometheus, Grafana, Alertmanager, and cAdvisor to monitor application performance, visualize metrics, and trigger alerts for real-time system health tracking.

---

## ⭐ Contributing

Feel free to fork this repository and enhance it further!

---

## 📜 License

This project is open-source and available under the MIT License.
