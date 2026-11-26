
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="CyberGuard SOC",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CYBERGUARD")
st.subheader("Security Operations Center")
st.caption("Cyber Attack Detection | Educational Simulation")

if "logs" not in st.session_state:
    st.session_state.logs = []

def add_log(ip, status):
    st.session_state.logs.append({
        "Time": datetime.now(),
        "IP Address": ip,
        "Status": status
    })

st.sidebar.header("Attack Simulation")

ip = st.sidebar.text_input(
    "Source IP Address", "192.0.2.15"
)

if st.sidebar.button("Simulate Normal Login"):
    add_log(ip, "SUCCESS")

if st.sidebar.button("Simulate Failed Login"):
    add_log(ip, "FAILED")

if st.sidebar.button("Simulate Brute Force Attack"):
    for i in range(10):
        add_log(ip, "FAILED")

if st.sidebar.button("Generate Normal Traffic"):
    for i in range(20):
        add_log(
            f"192.0.2.{random.randint(1, 100)}",
            "SUCCESS"
        )

if st.sidebar.button("Reset Dashboard"):
    st.session_state.logs = []

df = pd.DataFrame(
    st.session_state.logs,
    columns=["Time", "IP Address", "Status"]
)

failed = df[df["Status"] == "FAILED"]

recent = failed[
    failed["Time"] >= datetime.now() - timedelta(seconds=60)
] if not failed.empty else failed

counts = recent.groupby("IP Address").size()
threats = counts[counts >= 5]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Events", len(df))
c2.metric("Successful Logins", len(df) - len(failed))
c3.metric("Failed Logins", len(failed))
c4.metric("Active Threats", len(threats))

st.divider()

st.header("🚨 Security Alerts")

if threats.empty:
    st.success("No active threats detected.")
else:
    for address, attempts in threats.items():
        st.error(
            f"HIGH ALERT: Possible Brute Force Attack | "
            f"IP: {address} | Failed Attempts: {attempts}"
        )

if not df.empty:
    st.header("📊 Security Analytics")

    chart_data = df["Status"].value_counts().reset_index()
    chart_data.columns = ["Status", "Count"]

    fig = px.pie(
        chart_data,
        names="Status",
        values="Count",
        hole=0.5,
        color="Status",
        color_discrete_map={
            "SUCCESS": "#22c55e",
            "FAILED": "#ef4444"
        },
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.header("📋 Security Event Logs")

    st.dataframe(
        df.sort_values("Time", ascending=False),
        use_container_width=True
    )

    st.download_button(
        "Download Security Report",
        df.to_csv(index=False),
        file_name="security_report.csv",
        mime="text/csv"
    )

else:
    st.info("Generate traffic using the sidebar.")

st.divider()
st.caption("CyberGuard | Cybersecurity Student Project")
