import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core.ui import load_theme

st.set_page_config(page_title="About - Setu AI", page_icon="ℹ️", layout="wide")
load_theme()

st.title("ℹ️ About Setu AI")
st.write("An agentic proactive banking engagement platform.")

st.markdown("---")
st.markdown("### 🏗️ Architecture")

st.markdown("""
<div class="custom-card" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; flex-wrap: wrap;">
    <div style="text-align: center; width: 100px;">
        <div style="font-size: 30px;">📡</div>
        <div style="font-weight: bold; font-size: 14px;">Signal<br>Agent</div>
    </div>
    <div style="font-size: 24px; color: #94A3B8;">➔</div>
    <div style="text-align: center; width: 100px;">
        <div style="font-size: 30px;">🧠</div>
        <div style="font-weight: bold; font-size: 14px;">Reasoning<br>Agent</div>
    </div>
    <div style="font-size: 24px; color: #94A3B8;">➔</div>
    <div style="text-align: center; width: 100px;">
        <div style="font-size: 30px;">✍️</div>
        <div style="font-weight: bold; font-size: 14px;">Personalization<br>Agent</div>
    </div>
    <div style="font-size: 24px; color: #94A3B8;">➔</div>
    <div style="text-align: center; width: 100px;">
        <div style="font-size: 30px;">🚦</div>
        <div style="font-weight: bold; font-size: 14px;">Orchestration<br>Agent</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.info("**Data Flow:** All customer profiles, transaction histories, generated signals, decisions, and actual feedback are safely stored in a local SQLite database (`data/setu.db`). The orchestration agent checks this database to enforce strict notification frequency caps.")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 💻 Tech Stack")
    st.markdown("""
    - **Python 3**: Core backend language.
    - **Streamlit**: Rapid UI prototyping.
    - **Groq & Google Gemini**: Fast, intelligent LLM APIs.
    - **SQLite**: Lightweight, persistent local database.
    - **Plotly**: Interactive impact dashboards.
    """)

with col2:
    st.markdown("### 🛡️ Responsible AI")
    st.markdown("""
    - **Frequency Capping:** Built-in limits (max 2/week) to prevent notification fatigue.
    - **Explainable Decisions:** Every action logs a step-by-step reasoning trace for compliance review.
    - **Opt-Out Respecting:** Message tone is warm and non-pushy, strictly avoiding dark patterns.
    - **Synthetic Data:** All data in this prototype is fully synthetic; zero real customer data used.
    """)

st.markdown("---")
st.markdown("### 🚀 Roadmap if Selected")
st.markdown("""
1. **Real-time Event Triggers:** Moving from batch/on-demand processing to real-time event streaming (e.g., Kafka).
2. **API Integrations:** Connecting to real core banking and transaction APIs.
3. **RBI & Compliance Review:** Formalizing the reasoning trace format for internal audit teams.
4. **A/B Testing Framework:** Multi-armed bandit approach for optimizing message effectiveness.
5. **Fine-tuning:** Training smaller, specialized models on real engagement outcome data (accepted/ignored).
""")

st.markdown("---")
st.markdown("### 👥 Team")
st.write("Built with ❤️ for the Hackathon.")
