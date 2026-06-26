# Distributed XAI Framework

A high-performance, distributed Explainable AI (XAI) framework that delivers **real-time inference** while asynchronously computing **SHAP explanations** using Apache Kafka, Redis, and containerized workers.

The architecture separates **latency-sensitive prediction** from **computationally intensive explainability**, enabling sub-10ms inference while generating detailed feature attribution in the background.

---

# Architecture

```
                    +-------------------+
                    |    Streamlit UI   |
                    +---------+---------+
                              |
                              | Poll Results
                              |
                    +---------v---------+
                    |     FastAPI API   |
                    +---------+---------+
                              |
               +--------------+--------------+
               |                             |
        Fast Prediction                Push Request
               |                             |
               |                             v
               |                    Apache Kafka Topic
               |                 (xai-explanation-tasks)
               |                             |
               |                             |
               |                    +--------v--------+
               |                    |   XAI Workers   |
               |                    +--------+--------+
               |                             |
               |                     SHAP Computation
               |                             |
               +-----------------------------+
                                             |
                                             v
                                          Redis
                                             |
                                             |
                                      Streamlit UI
```

---

# Execution Telemetry Flow

## 1. Inference Ingestion (Fast Path)

A prediction request is submitted through the FastAPI gateway.

The API immediately:

* Executes the lightweight inference model
* Creates a state token in Redis

```
Status: In Kafka Queue...
```

* Returns the prediction to the user in **sub-10ms latency**

The user never waits for SHAP computation.

---

## 2. Event Injection

Simultaneously, the API publishes the raw feature vector into the Kafka topic:

```
xai-explanation-tasks
```

Kafka becomes the durable event queue separating prediction from explainability.

---

## 3. Decoupled Background Processing

Independent worker containers continuously consume Kafka partitions.

Each worker performs:

* SHAP value generation
* Heavy C++ matrix operations
* Feature importance computation
* Explanation generation

Since workers operate independently, API performance remains unaffected regardless of explanation complexity.

---

## 4. State Convergence

After computation finishes, the worker bypasses the API and writes the results directly into Redis.

The Redis record is updated from:

```
In Kafka Queue...
```

to

```
Completed
```

along with the computed explanation matrix.

---

## 5. Live Visualization

The Streamlit dashboard periodically polls the API.

When Redis indicates the explanation is complete, the UI automatically renders:

* SHAP explanations
* Feature importance
* Prediction telemetry
* Execution status
* Live explanation graphs

---

# Repository Structure

```
distributed-xai-framework/
│
├── docker-compose.yml      # Multi-container orchestration
├── Dockerfile              # Python + SHAP + C++ build image
├── requirements.txt        # FastAPI, Kafka, Redis, SHAP dependencies
├── app.py                  # FastAPI asynchronous gateway
├── worker.py               # Background SHAP processing engine
└── ui.py                   # Streamlit monitoring dashboard
```

---

# Technology Stack

* Python 3.11+
* FastAPI
* Streamlit
* Apache Kafka
* Redis
* Docker
* Docker Compose
* SHAP
* NumPy
* Pandas
* C++ Extensions

---

# Running the Project

## 1. Start the Distributed Cluster

From the project root directory, build and launch all services:

```bash
docker-compose up --build -d
```

This command automatically starts:

* FastAPI
* Kafka
* Zookeeper
* Redis
* SHAP Worker
* Streamlit Dashboard

> **Note:** The first build may take several minutes because Docker compiles the SHAP C++ extensions.

---

## 2. Verify Container Health

Ensure every service is running successfully:

```bash
docker-compose ps
```

You should see all containers in the **Up** state.

---

## 3. Open the Dashboard

### Streamlit Dashboard

```
http://localhost:8501
```

### FastAPI Swagger Documentation

```
http://localhost:8000/docs
```

From the dashboard you can:

* Submit predictions
* Monitor worker execution
* Track Kafka queue status
* Visualize SHAP explanations
* Observe execution telemetry

---

# Horizontal Scaling

One of the major advantages of this architecture is that the inference API never blocks on explanation generation.

When traffic spikes:

* FastAPI continues serving predictions immediately.
* Kafka buffers explanation requests.
* Workers independently process the queue.

To increase explanation throughput, simply launch additional worker containers.

Scale to three workers:

```bash
docker-compose up -d --scale worker=3
```

No application code changes are required.

Kafka automatically distributes queued explanation jobs across the available workers.

---

# Stopping the Cluster

Stop every service and remove containers, networks, and volumes:

```bash
docker-compose down -v
```

---

# Key Features

* Low-latency prediction API
* Asynchronous SHAP explanation generation
* Kafka-based event-driven architecture
* Redis-backed execution state management
* Live telemetry dashboard
* Horizontally scalable worker pool
* Containerized microservice deployment
* Production-ready distributed design

---

# Workflow Summary

```
Client
   │
   ▼
FastAPI
   │
   ├──────────────► Instant Prediction
   │                     │
   │                     ▼
   │                 Return Response
   │
   ▼
Kafka Queue
   │
   ▼
Worker Containers
   │
   ▼
Compute SHAP
   │
   ▼
Redis
   │
   ▼
Streamlit Dashboard
```

---

# Future Enhancements

* Kubernetes deployment with Helm charts
* Prometheus and Grafana monitoring
* Auto-scaling workers using KEDA
* GPU-accelerated SHAP computation
* Multi-model support
* Authentication and authorization
* Distributed tracing with OpenTelemetry
* CI/CD pipeline integration
* Persistent Kafka storage
* Cloud-native deployment on AWS, Azure, or GCP

---

# License

This project is intended as a reference implementation for building scalable, event-driven Explainable AI (XAI) systems using FastAPI, Kafka, Redis, Docker, and SHAP.
