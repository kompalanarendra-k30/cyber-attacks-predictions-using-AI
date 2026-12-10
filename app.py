import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
bundle = joblib.load(ROOT / "models" / "attack_classifier.joblib")
model, features = bundle["model"], bundle["features"]

st.set_page_config(page_title="AI Cyber Attack Prediction", page_icon="🛡️", layout="wide")
st.title("🛡️ AI-Based Cyber Attack Prediction")
st.caption("Educational defensive demo: classifies network-flow indicators using a Random Forest model.")

with st.sidebar:
    st.header("Network flow input")
    st.write("Enter observed flow statistics. Values are illustrative.")
    flow_duration_sec = st.number_input("Flow duration (seconds)", min_value=0.0, value=120.0, step=1.0)
    packet_rate = st.number_input("Packet rate", min_value=0.0, value=0.8, step=0.1)
    bytes_per_second = st.number_input("Bytes per second", min_value=0.0, value=25.0, step=1.0)
    unique_dst_ports = st.number_input("Unique destination ports", min_value=0, value=4, step=1)
    failed_login_attempts = st.number_input("Failed login attempts", min_value=0, value=0, step=1)
    inbound_ratio = st.slider("Inbound traffic ratio", 0.0, 1.0, 0.15, 0.01)
    connection_failure_rate = st.slider("Connection failure rate", 0.0, 1.0, 0.05, 0.01)
    predict = st.button("Analyze traffic", type="primary", use_container_width=True)

st.info("This model predicts a traffic category from aggregate features. It does not inspect packets, identify attackers, or guarantee detection.")
if predict:
    sample = pd.DataFrame([{
        "flow_duration_sec": flow_duration_sec,
        "packet_rate": packet_rate,
        "bytes_per_second": bytes_per_second,
        "unique_dst_ports": unique_dst_ports,
        "failed_login_attempts": failed_login_attempts,
        "inbound_ratio": inbound_ratio,
        "connection_failure_rate": connection_failure_rate
    }])[features]
    label = model.predict(sample)[0]
    probabilities = model.predict_proba(sample)[0]
    score = float(max(probabilities))
    c1,c2 = st.columns(2)
    c1.metric("Predicted traffic category", label.replace("_"," "))
    c2.metric("Model confidence", f"{score:.1%}")
    st.subheader("Class probabilities")
    st.bar_chart(pd.DataFrame({"Probability": probabilities}, index=model.classes_))
    if label == "Benign":
        st.success("The supplied flow resembles the benign examples in the training data.")
    else:
        st.warning(f"Potential {label.replace('_',' ')} pattern. Validate with logs and approved security tools before taking action.")

st.divider()
st.subheader("Try the sample dataset")
sample_df = pd.read_csv(ROOT / "data" / "network_traffic_sample.csv")
st.write(f"Sample records: **{len(sample_df):,}**")
st.dataframe(sample_df.head(10), use_container_width=True)
st.caption("Synthetic dataset generated for this portfolio project; not real enterprise telemetry.")
