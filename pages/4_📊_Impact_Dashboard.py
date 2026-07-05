import streamlit as st
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.ui import load_theme
from core import db
from agents import pipeline
from core.chart_theme import apply_dark_theme

st.set_page_config(page_title="Impact Dashboard - Setu AI", page_icon="📊", layout="wide")
load_theme()

st.title("📊 Impact Dashboard")
st.write("Monitor the autonomous engagement system at scale.")

# Fetch customers
customers = db.fetch_all("SELECT * FROM customers")
if not customers:
    st.error("No customers found. Did you run the database seeder?")
    st.stop()
    
# Batch Simulate section
col_b1, col_b2 = st.columns([3, 1])
with col_b1:
    st.write("Experience the full power of Setu AI by running the pipeline across the entire customer base in one click.")
with col_b2:
    if st.button("🚀 Batch Simulate All Customers", type="primary", use_container_width=True):
        progress_placeholder = st.empty()
        status_text = st.empty()
        
        for i, c in enumerate(customers):
            c_id = c['customer_id']
            status_text.text(f"Simulating Customer {i+1}/{len(customers)}: {c['name']}...")
            # Run without visual logging here to run quickly
            pipeline.run_pipeline(c_id)
            
            pct = int(((i + 1) / len(customers)) * 100)
            progress_placeholder.markdown(f'<div class="custom-progress-container"><div class="custom-progress-fill" style="width: {pct}%;"></div></div>', unsafe_allow_html=True)
            
        status_text.text("Batch simulation complete! Reloading dashboard...")
        time.sleep(1)
        st.rerun()

st.write("---")

# Fetch operational data
agent_logs = db.fetch_all("SELECT * FROM agent_logs")
feedback = db.fetch_all("SELECT * FROM feedback")

if not agent_logs:
    st.info("No agent logs found yet. Click the **Batch Simulate** button above to generate some data!")
    st.stop()

# Build Dataframes
logs_df = pd.DataFrame(agent_logs)
customers_df = pd.DataFrame(customers)
feedback_df = pd.DataFrame(feedback) if feedback else pd.DataFrame(columns=["feedback_id", "customer_id", "log_id", "response", "timestamp"])

# Merge customers into logs for segment filtering
logs_df = logs_df.merge(customers_df[['customer_id', 'segment']], on='customer_id', how='left')

col_filt1, col_filt2 = st.columns([1, 3])
with col_filt1:
    segments = ["All Segments"] + list(customers_df['segment'].unique())
    # Titlecase segments nicely
    display_segments = [s.replace('_', ' ').title() for s in segments]
    
    selected_display = st.selectbox("Filter by Segment", display_segments)
    
    if selected_display != "All Segments":
        # Find original value
        selected_segment = segments[display_segments.index(selected_display)]
        logs_df = logs_df[logs_df['segment'] == selected_segment]

st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns(2)

# 1. Bar chart of actions taken by type
with col1:
    st.markdown("#### Actions Selected by Agent")
    reasoning_logs = logs_df[logs_df['agent_name'] == 'reasoning_agent']
    if not reasoning_logs.empty:
        actions = []
        for out in reasoning_logs['output_json']:
            try:
                actions.append(json.loads(out).get("chosen_action", "unknown").replace('_', ' ').title())
            except:
                actions.append("Unknown")
        
        reasoning_logs = reasoning_logs.copy()
        reasoning_logs['action'] = actions
        
        # Remove 'No Action' for clearer insight into positive actions, or keep it. Let's keep it.
        action_counts = reasoning_logs['action'].value_counts().reset_index()
        action_counts.columns = ['Action', 'Count']
        
        fig1 = px.bar(action_counts, x='Action', y='Count', color='Action',
                      color_discrete_sequence=px.colors.qualitative.Prism)
        fig1.update_layout(showlegend=False, xaxis_title="", yaxis_title="Count", margin=dict(t=20))
        fig1 = apply_dark_theme(fig1)
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.write("No reasoning data available for this segment.")

# 2. Pie chart of channels used
with col2:
    st.markdown("#### Delivery Channel Distribution")
    orch_logs = logs_df[logs_df['agent_name'] == 'orchestration_agent']
    if not orch_logs.empty:
        channels = []
        for out in orch_logs['output_json']:
            try:
                data = json.loads(out)
                if data.get("deferred"):
                    channels.append("Deferred (Suppressed)")
                else:
                    channels.append(data.get("channel", "unknown").replace('_', ' ').title())
            except:
                channels.append("Unknown")
                
        orch_logs = orch_logs.copy()
        orch_logs['channel'] = channels
        
        channel_counts = orch_logs['channel'].value_counts().reset_index()
        channel_counts.columns = ['Channel', 'Count']
        
        fig2 = px.pie(channel_counts, names='Channel', values='Count', hole=0.4,
                      color_discrete_sequence=px.colors.qualitative.Pastel)
        fig2.update_traces(textposition='inside', textinfo='percent+label')
        fig2.update_layout(showlegend=False, margin=dict(t=20))
        fig2 = apply_dark_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.write("No orchestration data available.")

st.write("---")
col3, col4 = st.columns(2)

# 3. Funnel Chart (Sent -> Opened -> Accepted)
with col3:
    st.markdown("#### Projected Engagement Funnel")
    if not orch_logs.empty:
        sent_count = 0
        for ch in channels:
            if ch != "Deferred (Suppressed)" and ch != "Unknown":
                sent_count += 1
                
        # Opened is an estimated generic metric for demo
        opened_count = int(sent_count * 0.72)
        
        if selected_display != "All Segments":
            selected_segment = segments[display_segments.index(selected_display)]
            feedback_filtered = feedback_df[feedback_df['customer_id'].isin(logs_df['customer_id'])]
        else:
            feedback_filtered = feedback_df
            
        accepted_count = len(feedback_filtered[feedback_filtered['response'] == 'accepted']) if not feedback_filtered.empty else 0
        
        funnel_data = dict(
            number=[sent_count, opened_count, accepted_count],
            stage=["Successfully Delivered", "Opened by Customer (Est.)", "Accepted / Acted Upon"]
        )
        fig3 = px.funnel(funnel_data, x='number', y='stage')
        fig3.update_layout(margin=dict(t=20))
        fig3 = apply_dark_theme(fig3)
        st.plotly_chart(fig3, use_container_width=True)
    else:
        st.write("No data available.")

# 4. Frequency Capping Efficiency
with col4:
    st.markdown("#### Frequency Cap Efficiency")
    st.write("Setu automatically suppresses spam using intelligence.")
    if not reasoning_logs.empty and not orch_logs.empty:
        generated_count = len(reasoning_logs[reasoning_logs['action'] != 'No Action'])
        
        sent_real = 0
        cap_deferred = 0
        
        for out in orch_logs['output_json']:
            try:
                data = json.loads(out)
                if data.get("deferred") and "Frequency cap" in str(data.get("reason", "")):
                    cap_deferred += 1
                elif not data.get("deferred"):
                    sent_real += 1
            except:
                pass
                
        bar_data = pd.DataFrame({
            "Metric": ["Intended Nudges", "Successfully Sent", "Suppressed (Spam Prevented)"],
            "Count": [generated_count, sent_real, cap_deferred]
        })
        
        fig4 = px.bar(bar_data, x="Metric", y="Count", color="Metric", 
                      text="Count",
                      color_discrete_sequence=['#94A3B8', '#1D9E75', '#EF4444'])
        fig4.update_layout(showlegend=False, xaxis_title="", yaxis_title="Nudge Volume", margin=dict(t=20))
        fig4 = apply_dark_theme(fig4)
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.write("No data available.")
