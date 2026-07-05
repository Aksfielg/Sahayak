import streamlit as st
import os

def load_theme():
    # Load CSS
    theme_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "theme.css")
    if os.path.exists(theme_path):
        with open(theme_path) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
            
    # Custom Sidebar Navigation
    with st.sidebar:
        st.markdown("### 🏦 Setu AI")
        st.page_link("app.py", label="Home", icon="🏠")
        
        # We need to make sure the Customer Console is available.
        # Streamlit requires the exact filename for page_link if it is in pages/
        st.page_link("pages/2_👤_Customer_Console.py", label="Customer Console", icon="👤")
        st.page_link("pages/3_🧠_Agent_Reasoning.py", label="Agent Reasoning", icon="🧠")
        st.page_link("pages/4_📊_Impact_Dashboard.py", label="Impact Dashboard", icon="📊")
        st.page_link("pages/5_ℹ️_About.py", label="About & Architecture", icon="ℹ️")
        
        st.markdown("---")
        
        from core import config
        if config.MOCK_MODE:
            st.info("🔌 Running in Offline Demo Mode (Mock API)")
            
        st.markdown("<small style='color:#64748B;'>Agentic proactive banking</small>", unsafe_allow_html=True)
