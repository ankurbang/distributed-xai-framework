import json
import uuid
import redis
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from confluent_kafka import Producer
import numpy as np

app = FastAPI(title="Production Distributed XAI Gateway")

# Initialize persistent network data layer connections
# In docker-compose network, containers find each other by service name
r = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)

kafka_config = {'bootstrap.servers': 'kafka:9092', 'client.id': 'api-producer'}
producer = Producer(kafka_config)

class InferenceRequest(BaseModel):
    features: list[float]

@app.post("/predict")
async def predict(request: InferenceRequest):
    prediction_id = str(uuid.uuid4())
    
    # 1. Sync prediction logic path
    prediction = float(np.tanh(np.sum(request.features)))
    
    # 2. Commit initial state array to centralized Redis cache
    initial_payload = {"status": "In Kafka Queue...", "shap_values": None}
    r.set(prediction_id, json.dumps(initial_payload))

    # 3. Fire-and-forget payload over internal Kafka link
    xai_payload = {"prediction_id": prediction_id, "features": request.features}
    producer.produce('xai-explanation-tasks', key=prediction_id, value=json.dumps(xai_payload))
    producer.poll(0)

    return {"prediction_id": prediction_id, "prediction": prediction}

@app.get("/explanation/{prediction_id}")
async def get_explanation(prediction_id: str):
    cached_data = r.get(prediction_id)
    if not cached_data:
        raise HTTPException(status_code=404, detail="Transaction reference context missing")
    return json.loads(cached_data)