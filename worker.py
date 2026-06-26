import json
import time
import redis
from confluent_kafka import Consumer, KafkaError
import numpy as np
import shap

# Hook directly into infrastructure mesh networks
r = redis.Redis(host='redis', port=6379, db=0)

consumer_config = {
    'bootstrap.servers': 'kafka:9092',
    'group.id': 'xai-worker-production-group',
    'auto.offset.reset': 'earliest'
}

X_baseline = np.random.randn(100, 5)
explainer = shap.KernelExplainer(lambda X: np.tanh(np.sum(X, axis=1)), X_baseline)

def run_engine_worker():
    consumer = Consumer(consumer_config)
    consumer.subscribe(['xai-explanation-tasks'])
    print("🚀 Standalone Production Compute Instance Active. Subscribed to stream topology...")

    while True:
        msg = consumer.poll(1.0)
        if msg is None: continue
        if msg.error(): continue

        task_data = json.loads(msg.value().decode('utf-8'))
        pred_id = task_data['prediction_id']
        features = np.array(task_data['features']).reshape(1, -1)

        # Simulating complex, real-world deep learning framework delay
        time.sleep(2.0)
        shap_values = explainer.shap_values(features)

        # Directly update centralized Redis storage cache out-of-band
        completed_payload = {
            "status": "Completed",
            "shap_values": shap_values[0].tolist()
        }
        r.set(pred_id, json.dumps(completed_payload))
        print(f"⚙️ Flushed heavy calculation metrics to Redis cluster store for context key: {pred_id}")

if __name__ == "__main__":
    run_engine_worker()