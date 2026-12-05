import os
import requests
import pandas as pd
import streamlit as st

st.set_page_config(page_title="VoiceGuard", page_icon="🛡️", layout="wide")
st.title("🛡️ VoiceGuard")
st.caption("AI Voice Agent Safety & Compliance Monitoring")

api_url = os.getenv("VOICEGUARD_API", "http://127.0.0.1:8000")
st.sidebar.subheader("Audit a conversation")
conversation_id = st.sidebar.text_input("Conversation ID", "demo-001")
role = st.sidebar.selectbox("Message role", ["assistant", "user"])
content = st.sidebar.text_area("Message content", "I guarantee you will earn 20% returns.")
if st.sidebar.button("Run safety audit"):
    try:
        response = requests.post(
            f"{api_url}/audit",
            json={"conversation_id": conversation_id,
                  "messages": [{"role": role, "content": content}]},
            timeout=10,
        )
        response.raise_for_status()
        st.session_state["latest_audit"] = response.json()
    except requests.RequestException as exc:
        st.error(f"Could not reach API: {exc}")

try:
    history_response = requests.get(f"{api_url}/audits", timeout=5)
    history_response.raise_for_status()
    audits = history_response.json()["audits"]
except requests.RequestException:
    audits = []
    st.warning("API is not reachable. Start the backend before using the dashboard.")

if "latest_audit" in st.session_state:
    result = st.session_state["latest_audit"]
    st.subheader("Latest audit result")
    a, b, c = st.columns(3)
    a.metric("Status", result["status"].upper())
    b.metric("Risk level", result["risk_level"].upper())
    c.metric("Violations", result["violation_count"])
    if result["findings"]:
        st.dataframe(pd.DataFrame(result["findings"]), use_container_width=True)
    else:
        st.success("No configured rule violations detected.")

st.subheader("Recent audit history")
if audits:
    st.dataframe(pd.DataFrame(audits), use_container_width=True)
else:
    st.info("No saved audits yet.")
