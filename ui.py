import streamlit as st
import requests
import time
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Docker Cluster Framework Telemetry", layout="wide")
st.title("Enterprise Production Architecture Telemetry (Docker Container Network)")

st.sidebar.header("🎛️ Input Context Stream Matrix")
features = [st.sidebar.slider(f"Feature Vector {i+1}", -3.0, 3.0, float(v)) for i, v in enumerate([0.5, -1.2, 1.8, -0.5, 0.9])]

col1, col2 = st.columns(2)

with col1:
    st.subheader("⚡ Synchronous Application Interface")
    if st.button("🚀 Execute Inbound Realtime Metric Transaction", type="primary"):
        start_time = time.time()
        try:
            # Connect directly to the internal API service endpoint
            res = requests.post("http://api:8000/predict", json={"features": features}).json()
            st.success(f"Response Received in {(time.time() - start_time)*1000:.1f} ms")
            st.metric(label="Model Output Response Probability Vector", value=f"{res['prediction']:.4f}")
            st.session_state['active_id'] = res['prediction_id']
        except Exception:
            st.error("API Connection exception encountered. Checking service status mesh...")

with col2:
    st.subheader("⏳ Out-Of-Band Distributed Async Pipeline Execution Tracker")
    if 'active_id' in st.session_state:
        pred_id = st.session_state['active_id']
        status_box, chart_box = st.empty(), st.empty()
        
        with st.spinner("Monitoring independent computing array pipeline clusters..."):
            for _ in range(40):
                try:
                    state = requests.get(f"http://api:8000/explanation/{pred_id}").json()
                    if state["status"] == "Completed":
                        status_box.success("🎉 SHAP Matrix Telemetry Synced from Redis Storage Partition!")
                        df = pd.DataFrame({'Vector Parameters': [f'Param {i+1}' for i in range(5)], 'Weights': state['shap_values']})
                        fig, ax = plt.subplots(figsize=(6, 3.5))
                        ax.barh(df['Vector Parameters'], df['Weights'], color=['#ff0051' if x > 0 else '#008bfb' for x in df['Weights']])
                        chart_box.pyplot(fig)
                        break
                    else:
                        status_box.warning(f"Shared Cluster Job State: **{state['status']}**")
                        time.sleep(0.4)
                except Exception: break