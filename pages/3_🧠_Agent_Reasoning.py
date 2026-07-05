import streamlit as st
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.ui import load_theme
from core import db

st.set_page_config(page_title="Agent Reasoning - Setu AI", page_icon="🧠", layout="wide")
load_theme()

st.title("🧠 Agent Reasoning & Trace")
st.write("Full transparency and explainability for every autonomous decision.")

if "selected_customer" not in st.session_state or not st.session_state.selected_customer:
    st.info("No customer selected. Please run a customer in the Customer Console first.")
    st.page_link("pages/2_👤_Customer_Console.py", label="Go to Customer Console", icon="👤")
    st.stop()

selected_id = st.session_state.selected_customer
if selected_id not in st.session_state.get("results_cache", {}):
    st.info(f"Customer {selected_id} has not been processed yet. Please run them in the Customer Console.")
    st.page_link("pages/2_👤_Customer_Console.py", label="Go to Customer Console", icon="👤")
    st.stop()

result = st.session_state.results_cache[selected_id]
trace = result["trace"]
logs = result["logs"]

st.markdown(f"### Reasoning Trace for {result['customer_name']}")
st.markdown("<br>", unsafe_allow_html=True)

agent_names = ["signal_agent", "reasoning_agent", "personalization_agent", "orchestration_agent"]

# Query all logs for this customer and map them
all_logs = db.fetch_all("SELECT * FROM agent_logs WHERE customer_id = ? ORDER BY log_id ASC", (selected_id,))

# Keep only the ones matching our current run log_ids
log_dict = {log['log_id']: log for log in all_logs}

def get_badge(provider):
    if not provider:
        provider = "unknown"
    p_lower = provider.lower()
    if "mock" in p_lower:
        return f"<span class='badge info'>MOCK API</span>"
    elif "groq" in p_lower:
        return f"<span class='badge success'>GROQ</span>"
    elif "gemini" in p_lower:
        return f"<span class='badge success'>GEMINI</span>"
    else:
        return f"<span class='badge'>RULE-BASED</span>"

def render_agent_expander(agent_name, display_name, emoji, trace_data):
    log_id = logs.get(agent_name)
    log_data = log_dict.get(log_id, {})
    
    provider = log_data.get('provider_used', 'unknown')
    latency = log_data.get('latency_ms', 0)
    input_sum = log_data.get('input_summary', 'N/A')
    
    with st.expander(f"{emoji} {display_name}", expanded=True):
        col1, col2 = st.columns([3, 1])
        with col2:
            dot_class = "dot-mock" if "mock" in provider.lower() or provider == "unknown" else "dot-real"
            st.markdown(f"<div style='text-align:right;'><span class='status-dot {dot_class}'></span> {get_badge(provider)} <br><small style='color:#64748B;'>Latency: {latency}ms</small></div>", unsafe_allow_html=True)
        with col1:
            st.markdown(f"**Input Context:** {input_sum}")
            
        st.markdown("**Output Payload:**")
        if isinstance(trace_data, dict) or isinstance(trace_data, list):
            st.json(trace_data)
        else:
            st.write(trace_data)

render_agent_expander("signal_agent", "Signal Detection Agent", "📡", trace.get("signals"))
render_agent_expander("reasoning_agent", "Reasoning & Decision Agent", "🧠", trace.get("decision"))
render_agent_expander("personalization_agent", "Personalization Agent", "✍️", trace.get("message"))
render_agent_expander("orchestration_agent", "Orchestration Agent", "🚦", trace.get("delivery"))

st.write("---")
st.markdown("### 📋 Plain-English Compliance Audit")

signals = trace.get("signals", [])
decision = trace.get("decision", {})
delivery = trace.get("delivery", {})

evidence = "No specific signals were detected."
if signals:
    evidence = signals[0].get("evidence", "Multiple behavioral signals were flagged.")
    
    # Check if evidence doesn't end with a punctuation
    if not evidence.endswith('.') and not evidence.endswith('!'):
        evidence += "."

reasoning = decision.get("reasoning", "No action was determined to be necessary.")

action = decision.get("chosen_action", "no_action").replace("_", " ")

if not delivery.get("deferred"):
    delivery_text = f"The message was successfully scheduled for delivery via **{delivery.get('channel')}** at **{delivery.get('send_time')}**."
else:
    delivery_text = f"However, delivery was **deferred** because: {delivery.get('reason')}."

audit_summary = f"**Why did Setu decide this?**\n\nFor this customer, the system observed that: {evidence} Based on this, the reasoning agent determined that: {reasoning} The chosen action was **'{action}'**. \n\n{delivery_text}"

st.info(audit_summary)
