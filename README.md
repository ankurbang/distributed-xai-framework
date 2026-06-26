Execution Telemetry Flow:
Inference Ingestion (FastPath): The user triggers a request through the FastAPI gateway. The API runs the lightweight model prediction instantly, initializes a state token in Redis ("In Kafka Queue..."), and hands the response straight back to the user in sub-10ms.

Event Injection: Concurrently, the API pushes the raw input features to an Apache Kafka topic (xai-explanation-tasks).

Decoupled Processing: Distributed XAI Workers pull jobs from the Kafka partition queue. The worker runs the intensive background SHAP/C++ matrix evaluations in an isolated container loop.

State Convergence: Once computed, the worker bypasses the API completely and commits the final weights matrix directly into Redis, updating the state to "Completed".

Live Visualization: The UI layer polls the API, fetches the structural results from Redis, and streams the visual graph.

Repository Layout
Plaintext
distributed-xai-framework/
├── docker-compose.yml     # Multi-container orchestration blueprint
├── Dockerfile             # Unified multi-stage Python setup with C++ modules
├── requirements.txt       # Production library manifest (FastAPI, Kafka, Redis, SHAP)
├── app.py                 # Asynchronous FastAPI cluster gateway
├── worker.py              # Heavy background SHAP execution engine
└── ui.py                  # Live Streamlit metric dashboard portal

Steps to Run the Project Locally
Follow these straightforward commands to spin up the entire distributed container network on your local machine:

1. Start the Docker Cluster
Run the following command in your terminal from the root folder of this repository. This will automatically download, build, and launch all services (Kafka, Zookeeper, Redis, FastAPI, Workers, and the UI) in the background:

Bash
docker-compose up --build -d
Note: The initial build might take a couple of minutes as Docker compiles the underlying SHAP C++ extensions inside the container environment.

2. Verify Container Health
Ensure all 5 containers are up, healthy, and actively running:

Bash
docker-compose ps
3. Open the Dashboard
Open your web browser and navigate to the live monitoring UI to execute predictions and monitor the async pipeline telemetry:

Plaintext
http://localhost:8501
(You can also access the interactive FastAPI Swagger documentation at http://localhost:8000/docs)

Enterprise Horizontal Scaling
One of the primary benefits of this architecture is its ability to absorb heavy traffic spikes. If your application starts receiving a high volume of incoming prediction requests, your API won't slow down because Kafka safely queues the heavy math tasks.

To process those queued explanation calculations faster, you can scale out the heavy background processing engine to multiple parallel worker instances live, without modifying code or taking down the cluster:

Bash
# Automatically spin up 3 independent copies of the worker container 
# to drain the Kafka queue concurrently in parallel!
docker-compose up -d --scale worker=3
 Stopping and Cleaning Up
To stop all running microservices and completely clean up the local container instances and network volumes, run:

Bash
docker-compose down -v
