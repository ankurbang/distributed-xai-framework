# High-Performance Distributed Explainable AI (XAI) Framework

A production-grade, fully containerized **Distributed Explainable AI (XAI) platform** designed to execute computationally intensive explanation algorithms such as **SHAP** and **LIME** asynchronously without degrading real-time machine learning inference performance.

Traditional Explainable AI solutions often compute explanations synchronously, significantly increasing API latency and reducing throughput. This project addresses that challenge by introducing an **event-driven microservices architecture** where predictions are returned immediately while explanation requests are processed independently through **Apache Kafka**, computed by distributed worker services, and cached in **Redis** for fast retrieval.

The result is a scalable, fault-tolerant, and production-ready architecture suitable for modern AI systems requiring both **high performance** and **model transparency**.

---

## Features

* Production-ready distributed microservices architecture
* Event-driven asynchronous processing
* Real-time prediction API with FastAPI
* Distributed SHAP/LIME explanation workers
* Apache Kafka message streaming
* Redis-based centralized state management
* Horizontally scalable worker containers
* Fully Dockerized deployment
* Interactive Streamlit dashboard
* Fault-tolerant and loosely coupled services
* Low-latency prediction serving
* High-throughput explanation processing

---

# Motivation

Explainability techniques such as **SHAP** and **LIME** provide valuable insight into machine learning predictions but are computationally expensive. Executing these algorithms directly within a prediction endpoint increases response latency, negatively impacting user experience and limiting scalability.

This project decouples explanation generation from prediction serving by introducing an asynchronous processing pipeline.

When a prediction request arrives:

1. The FastAPI service performs inference.
2. The prediction is immediately returned to the client.
3. An explanation request is published to Apache Kafka.
4. Multiple worker services consume requests in parallel.
5. SHAP/LIME explanations are generated independently.
6. Results are stored inside Redis.
7. Clients or dashboards retrieve explanations asynchronously.

This design enables production AI systems to remain highly responsive while still providing detailed explainability.

---

# System Architecture

```text
                           HTTP Request
                                 │
                                 ▼
                      ┌────────────────────┐
                      │     FastAPI API    │
                      │ Prediction Service │
                      └─────────┬──────────┘
                                │
                Immediate Response
                                │
                                ▼
                  Prediction + Prediction ID
                                │
                                ▼
                     Apache Kafka Message Bus
                                │
          ┌─────────────────────┼─────────────────────┐
          ▼                     ▼                     ▼
   XAI Worker 1          XAI Worker 2          XAI Worker N
  (SHAP / LIME)         (SHAP / LIME)         (SHAP / LIME)
          │                     │                     │
          └─────────────────────┼─────────────────────┘
                                ▼
                          Redis Cache
                                │
                                ▼
                      Streamlit Dashboard
```

---

# Technology Stack

| Component            | Technology     |
| -------------------- | -------------- |
| Backend API          | FastAPI        |
| Machine Learning     | Scikit-learn   |
| Explainability       | SHAP, LIME     |
| Message Queue        | Apache Kafka   |
| State Cache          | Redis          |
| Dashboard            | Streamlit      |
| Containerization     | Docker         |
| Orchestration        | Docker Compose |
| Programming Language | Python         |

---

# Project Structure

```text
distributed-xai-framework/

├── api/
│   ├── main.py
│   ├── producer.py
│   ├── inference.py
│   └── requirements.txt
│
├── worker/
│   ├── consumer.py
│   ├── shap_worker.py
│   ├── lime_worker.py
│   └── requirements.txt
│
├── dashboard/
│   ├── app.py
│   └── requirements.txt
│
├── models/
│   └── trained_model.pkl
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Processing Pipeline

```text
              Client
                 │
                 ▼
         POST /predict
                 │
                 ▼
       FastAPI loads model
                 │
                 ▼
      Perform ML inference
                 │
      ┌──────────┴──────────┐
      │                     │
      ▼                     ▼
Return Prediction      Publish Message
Immediately             to Kafka
                              │
                              ▼
                        Kafka Topic
                              │
          ┌───────────────────┼────────────────────┐
          ▼                   ▼                    ▼
      Worker 1           Worker 2            Worker 3
          │                   │                    │
          ▼                   ▼                    ▼
   Compute SHAP        Compute SHAP        Compute LIME
          │                   │                    │
          └───────────────────┼────────────────────┘
                              ▼
                        Store Results
                         inside Redis
                              │
                              ▼
                    Streamlit Dashboard
```

---

# Running the Project

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/distributed-xai-framework.git

cd distributed-xai-framework
```

---

## 2. Build and Launch All Services

This command automatically downloads images, builds containers, and launches the complete distributed cluster.

```bash
docker-compose up --build -d
```

---

## 3. Verify Running Containers

```bash
docker-compose ps
```

Expected services:

* FastAPI
* Kafka
* Zookeeper
* Redis
* Worker
* Streamlit Dashboard

---

## 4. Open the Dashboard

```
http://localhost:8501
```

---

## 5. Scale Worker Containers

Launch multiple worker replicas to process Kafka messages concurrently.

```bash
docker-compose up -d --scale worker=3
```

Kafka automatically distributes explanation requests among the available workers.

Example:

```text
Kafka

├── Worker 1
├── Worker 2
└── Worker 3
```

---

## 6. Stop the Cluster

```bash
docker-compose down -v
```

---

# Why Apache Kafka?

Kafka serves as the backbone of the asynchronous communication layer.

Instead of blocking the prediction API while SHAP or LIME computes explanations, prediction requests are published as events.

Benefits include:

* Asynchronous processing
* High throughput
* Horizontal scalability
* Loose service coupling
* Fault tolerance
* Reliable message delivery
* Event streaming architecture

---

# Why Redis?

Redis functions as a centralized state store shared across all microservices.

It provides:

* Fast retrieval of explanation results
* Shared cache for distributed workers
* Temporary prediction storage
* Real-time dashboard updates
* Low-latency access

---

# Horizontal Scaling

The framework scales effortlessly by increasing the number of worker replicas.

```bash
docker-compose up -d --scale worker=10
```

Kafka automatically balances messages across all running workers.

```text
                   Kafka

        ┌────────────┼────────────┐
        ▼            ▼            ▼
    Worker 1     Worker 2     Worker 3
        ▼            ▼            ▼
    Worker 4     Worker 5     Worker 6
        ▼            ▼            ▼
    Worker 7     Worker 8     Worker 9
                       ▼
                  Worker 10
```

This enables explanation generation throughput to grow almost linearly with the number of worker containers.

---

# Performance Benefits

| Traditional XAI           | Distributed XAI Framework    |
| ------------------------- | ---------------------------- |
| Blocking API              | Non-blocking API             |
| High inference latency    | Low inference latency        |
| Single explanation worker | Parallel distributed workers |
| Tight coupling            | Event-driven architecture    |
| Difficult to scale        | Horizontal scalability       |
| Limited throughput        | High throughput              |
| Sequential processing     | Concurrent processing        |
| Monolithic design         | Microservices architecture   |

---

# Future Improvements

* Kubernetes deployment
* Helm charts
* GPU-accelerated SHAP computation
* Auto-scaling with Kubernetes HPA
* Prometheus monitoring
* Grafana dashboards
* OpenTelemetry distributed tracing
* GitHub Actions CI/CD
* Model registry integration
* Multi-model serving
* Authentication and authorization
* Dead Letter Queue (DLQ)
* Exactly-once Kafka semantics
* Persistent explanation history
* Multi-node Kafka cluster

---

# Skills Demonstrated

This project demonstrates practical experience with:

* Distributed Systems
* Event-Driven Architecture
* Microservices
* Machine Learning Infrastructure
* Explainable AI (XAI)
* Apache Kafka
* Redis
* FastAPI
* Docker
* Docker Compose
* Python
* Scikit-learn
* SHAP
* LIME
* Asynchronous Programming
* Horizontal Scaling
* Backend Engineering
* Production AI Systems
* System Design
* Containerized Deployments

---

# Example Workflow

```text
1. User submits prediction request

        │

2. FastAPI performs inference

        │

3. API immediately returns prediction

        │

4. Explanation request published to Kafka

        │

5. Distributed workers consume message

        │

6. SHAP/LIME explanation generated

        │

7. Explanation stored in Redis

        │

8. Dashboard displays completed explanation
```

---

# License

This project is released under the **MIT License**.

---

# Author

**Ankur Bang**

If you found this project useful, consider giving the repository a ⭐ on GitHub.
