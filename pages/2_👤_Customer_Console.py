import streamlit as st
import json
import datetime
import time

st.set_page_config(page_title="Customer Console - Setu AI", page_icon="👤", layout="wide")

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.ui import load_theme
from core import db
from agents import pipeline

load_theme()

st.title("👤 Customer Console")

# Initialize session state cache
if "results_cache" not in st.session_state:
    st.session_state.results_cache = {}
if "selected_customer" not in st.session_state:
    st.session_state.selected_customer = None

# 1. Left column: Searchable selectbox
customers = db.fetch_all("SELECT * FROM customers")
if not customers:
    st.error("No customers found. Did you run the database seeder?")
    st.stop()

col_left, col_right = st.columns([1, 2], gap="large")

with col_left:
    st.markdown("### Select Customer")
    
    # Format options for selectbox
    customer_options = {c['customer_id']: f"{c['name']} ({c['segment']})" for c in customers}
    
    selected_id = st.selectbox(
        "Search customers...",
        options=list(customer_options.keys()),
        format_func=lambda x: customer_options[x],
        index=0
    )
    
    st.session_state.selected_customer = selected_id
    
    # Mini profile card
    customer = next(c for c in customers if c['customer_id'] == selected_id)
    
    products_parsed = json.loads(customer['products_held']) if customer['products_held'] else []
    products_str = ", ".join([p.replace('_', ' ').title() for p in products_parsed])
    
    st.markdown(f"""
    <div class='custom-card' style='margin-top: 1rem;'>
        <h4 style='margin-top:0;'>{customer['name']}</h4>
        <p style='color: #94A3B8; margin-bottom: 1rem;'>{customer['segment'].title()} • {customer['city']}</p>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
            <strong>Savings Balance:</strong>
            <span style='color: #1D9E75; font-weight: 600;'>₹{customer['savings_balance']:,.2f}</span>
        </div>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
            <strong>App Usage:</strong>
            <span>{customer['app_usage_frequency'].title()}</span>
        </div>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
            <strong>Products Held:</strong>
            <span style='text-align: right; max-width: 60%;'>{products_str}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("🚀 Run Setu AI", type="primary", use_container_width=True)

with col_right:
    st.markdown("### Agentic Orchestration")
    
    if run_btn:
        stepper_ph = st.empty()
        
        def render_stepper(step=0):
            steps_html = "<div class='stepper-container'>"
            labels = ["Signal Agent analyzing data", "Reasoning Agent evaluating signals", "Personalization Agent drafting content", "Orchestration Agent determining delivery"]
            icons = ["📡", "🧠", "✍️", "🚦"]
            
            for i in range(4):
                if i < step:
                    steps_html += f"<div class='step-item completed'><div class='step-icon'>{icons[i]}</div> {labels[i]} <span style='color:var(--primary-teal); margin-left:auto;'>✓</span></div>"
                elif i == step:
                    steps_html += f"<div class='step-item active'><div class='step-icon'>{icons[i]}</div> {labels[i]} <div class='step-spinner' style='margin-left:auto;'></div></div>"
                else:
                    steps_html += f"<div class='step-item'><div class='step-icon' style='background:transparent; border:1px solid rgba(255,255,255,0.1);'>{icons[i]}</div> {labels[i]}</div>"
            steps_html += "</div>"
            stepper_ph.markdown(steps_html, unsafe_allow_html=True)
            
        render_stepper(0)
        time.sleep(0.6)
        
        result = pipeline.run_pipeline(selected_id)
        if "error" in result:
            st.error(result["error"])
            st.stop()
            
        render_stepper(1)
        time.sleep(0.6)
        
        render_stepper(2)
        time.sleep(0.6)
        
        render_stepper(3)
        time.sleep(0.6)
        
        render_stepper(4)
        time.sleep(0.4)
        stepper_ph.empty()
        
        st.session_state.results_cache[selected_id] = result
        
    # Render cached result if exists
    if selected_id in st.session_state.results_cache:
        result = st.session_state.results_cache[selected_id]
        trace = result['trace']
        logs = result['logs']
        
        decision = trace['decision']
        delivery = trace['delivery']
        message = trace['message']
        
        st.markdown("<div class='slide-up-fade'>", unsafe_allow_html=True)
        st.markdown("#### Execution Result")
        
        if delivery.get("deferred"):
            st.success("✅ **Setu decided no engagement is needed right now.**")
            st.info(f"**Reasoning:** {delivery.get('reason') or decision.get('reasoning')}")
        else:
            # Show the mock notification
            st.info(f"**Decision:** {decision.get('chosen_action')} (Priority: {decision.get('priority_score')})\n\n**Reasoning:** {decision.get('reasoning')}")
            
            # Mobile Mockup
            st.markdown(f"""
            <div class='phone-mockup'>
                <div style='text-align: center; margin-bottom: 1rem; color: #94A3B8; font-size: 0.8rem; font-weight: bold;'>
                    📱 {delivery.get('channel').replace('_', ' ').title()} • {delivery.get('send_time')}
                </div>
                
                <div class='message-bubble'>
                    <strong style='color:#1D9E75;'>English Version:</strong><br><br>
                    {message.get('message_en')}
                </div>
                
                <div class='message-bubble'>
                    <strong style='color:#2F6FED;'>Hindi Version:</strong><br><br>
                    {message.get('message_hi')}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Simulate feedback buttons
            st.markdown("#### Simulate Customer Response")
            col_fb1, col_fb2, col_fb3 = st.columns(3)
            
            log_id = logs.get('orchestration_agent')
            
            def save_feedback(resp):
                db.execute_query(
                    "INSERT INTO feedback (customer_id, log_id, response, timestamp) VALUES (?, ?, ?, ?)",
                    (selected_id, log_id, resp, datetime.datetime.now().isoformat())
                )
            
            if col_fb1.button("👍 Accepted", use_container_width=True):
                save_feedback("accepted")
                st.toast(f"Feedback 'Accepted' saved to database!", icon="✅")
            if col_fb2.button("👎 Ignored", use_container_width=True):
                save_feedback("ignored")
                st.toast(f"Feedback 'Ignored' saved to database!", icon="✅")
            if col_fb3.button("🚫 Opted out", use_container_width=True):
                save_feedback("opted_out")
                st.toast(f"Feedback 'Opted out' saved to database!", icon="✅")
                
            st.markdown("<hr>", unsafe_allow_html=True)
            export_text = f"""# Setu AI Engagement Plan: {result['customer_name']}
            
## 1. Signals Detected
{json.dumps([s.get('signal_type') for s in trace['signals']] if trace['signals'] else [], indent=2)}

## 2. Decision & Reasoning
Action: {decision.get('chosen_action')} (Priority: {decision.get('priority_score')})
Reasoning: {decision.get('reasoning')}

## 3. Personalized Message
English: {message.get('message_en')}
Hindi: {message.get('message_hi')}

## 4. Delivery Plan
Channel: {delivery.get('channel')}
Time: {delivery.get('send_time')}
Deferred: {delivery.get('deferred')}
Reason: {delivery.get('reason')}
"""
            st.download_button("📥 Export Engagement Plan (.md)", data=export_text, file_name=f"Setu_Plan_{result['customer_name'].replace(' ', '_')}.md", mime="text/markdown", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("Select a customer and click 'Run Setu AI' to see the pipeline in action.")
