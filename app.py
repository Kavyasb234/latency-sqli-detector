import streamlit as st
import time
import random
from detector import LatencyDetector

st.set_page_config(page_title="SQLi Monitor", layout="wide")

st.title("🚨 Latency-Based SQL Injection Monitor")

st.write("SQLite database is simulated. Detects time-based SQL injection using latency.")

# -----------------------------
# Controls
# -----------------------------
steps = st.slider("Total Steps", 50, 300, 100)
attack_prob = st.slider("Attack Probability", 0.0, 1.0, 0.5)
delay = st.slider("Injected Delay (seconds)", 1.0, 5.0, 4.0)
window = st.slider("Lag Window Size", 3, 10, 5)

# session state
if "running" not in st.session_state:
    st.session_state.running = False

if st.button("Start Monitoring"):
    st.session_state.running = True

if st.button("Stop Monitoring"):
    st.session_state.running = False

# -----------------------------
# Monitoring
# -----------------------------
if st.session_state.running:
    detector = LatencyDetector(window_size=window, threshold=0.5)

    st.subheader("Monitoring Output")

    for i in range(steps):
        start_time = time.time()

        # normal query
        time.sleep(random.uniform(0.01, 0.1))

        # simulate attack
        if random.random() < attack_prob:
            time.sleep(delay)

        latency = time.time() - start_time

        detected, msg = detector.detect(latency)

        if detected:
            st.error(msg)
        else:
            st.success(msg)

        time.sleep(0.3)