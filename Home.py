import streamlit as st
import time
from devices import devices, update_device_state, logs
from datetime import datetime

st.set_page_config(page_title="IoT Security Dashboard", page_icon="🔒", layout="wide")
st.title("🔒 IoT Security Monitoring Dashboard")
st.markdown("Monitors all IoT devices and detects anomalies.")

refresh_rate = st.sidebar.slider("⏱ Refresh every (seconds)", 1, 10, 2)
placeholder = st.empty()

while True:
    update_device_state()
    table_data = []
    for name, data in devices.items():
        table_data.append({
            "Device": name,
            "Type": data["type"],
            "Status": data["status"],
            "Health": data["health"],
            "Firmware": data["firmware"],
            "Purpose": data["purpose"],
            "Anomaly": "⚠️" if data["anomaly"] else "OK",
            "Last Update": data.get("last_update", datetime.now().strftime("%H:%M:%S"))
        })

    with placeholder.container():
        st.subheader("📊 Devices Status")
        st.table(table_data)

        st.subheader("🚨 Recent Alerts")
        recent_alerts = [log for log in logs if log.get("anomaly")]
        if recent_alerts:
            st.table(recent_alerts[-10:])
        else:
            st.write("No alerts detected.")

    time.sleep(refresh_rate)
