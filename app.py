import streamlit as st
import streamlit.components.v1 as components
import os
import sys

# Must be the very first Streamlit command
st.set_page_config(page_title="Setu AI - Premium Demo", page_icon="🏦", layout="wide")

sys.path.insert(0, os.path.dirname(__file__))
from core.ui import load_theme

load_theme()

# 1. Premium Hero Section
st.markdown("""
<div class="hero-animated">
    <div class="glow-orb"></div>
    <div class="fade-in-up delay-1" style="position:relative; z-index:2;">
        <h1 class="hero-title" style="margin-bottom: 0;">Setu AI</h1>
    </div>
    <div class="fade-in-up delay-2" style="position:relative; z-index:2;">
        <p class="hero-subtitle" style="margin-top: 10px;">Agentic AI that engages every banking customer, proactively — before they have to ask.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# CTA Button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown('<div class="premium-btn fade-in-up delay-3">', unsafe_allow_html=True)
    if st.button("🚀 Launch Live Demo", type="primary", use_container_width=True):
        st.switch_page("pages/2_👤_Customer_Console.py")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="section-spacer"></div>', unsafe_allow_html=True)

# 2. Problem Statement
st.markdown("<h3 class='fade-in-up delay-1'>The Challenge</h3>", unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='custom-card fade-in-up delay-2' style='height: 100%;'><strong>Customer Acquisition</strong><br><br><span style='color:var(--text-muted)'>Banks struggle to acquire right-fit customers at scale without massive ad spend.</span></div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='custom-card fade-in-up delay-3' style='height: 100%;'><strong>Digital Adoption</strong><br><br><span style='color:var(--text-muted)'>Many customers stick to branches; getting them to adopt digital channels is hard.</span></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='custom-card fade-in-up delay-4' style='height: 100%; border-color: var(--primary-teal) !important;'><strong>Digital Engagement (Our Focus)</strong><br><br><span style='color:var(--text-light)'>Creating meaningful engagement beyond transactional banking is rare. Agentic AI autonomously assists with this proactively.</span></div>", unsafe_allow_html=True)

st.markdown('<div class="section-spacer"></div>', unsafe_allow_html=True)

# 3. How it works (Horizontal Flow)
st.markdown("<h3 class='fade-in-up delay-1'>How Setu AI Works</h3>", unsafe_allow_html=True)
st.markdown("""
<div class="agent-flow-container">
    <div class="agent-card stagger-0">
        <div class="agent-icon">📡</div>
        <div style="font-weight: 600; font-size: 1.1rem; margin-bottom: 0.5rem; color: #E6E9F0;">1. Signal</div>
        <div style="font-size: 0.9rem; color: var(--text-muted);">Monitors customer data to detect behavioral signals (idle funds, EMI risk).</div>
    </div>
    
    <div class="flow-connector conn-stagger-1"><div class="animated-arrow"></div></div>
    
    <div class="agent-card stagger-1">
        <div class="agent-icon">🧠</div>
        <div style="font-weight: 600; font-size: 1.1rem; margin-bottom: 0.5rem; color: #E6E9F0;">2. Reasoning</div>
        <div style="font-size: 0.9rem; color: var(--text-muted);">Analyzes signals and maps them to a strictly compliant action catalog.</div>
    </div>
    
    <div class="flow-connector conn-stagger-2"><div class="animated-arrow"></div></div>
    
    <div class="agent-card stagger-2">
        <div class="agent-icon">✍️</div>
        <div style="font-weight: 600; font-size: 1.1rem; margin-bottom: 0.5rem; color: #E6E9F0;">3. Personalize</div>
        <div style="font-size: 0.9rem; color: var(--text-muted);">Crafts warm, compliant messages customized to the user in multiple languages.</div>
    </div>
    
    <div class="flow-connector conn-stagger-3"><div class="animated-arrow"></div></div>
    
    <div class="agent-card stagger-3">
        <div class="agent-icon">🚦</div>
        <div style="font-weight: 600; font-size: 1.1rem; margin-bottom: 0.5rem; color: #E6E9F0;">4. Orchestrate</div>
        <div style="font-size: 0.9rem; color: var(--text-muted);">Enforces frequency caps and optimizes delivery channels natively.</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-spacer"></div>', unsafe_allow_html=True)

# 4. Differentiators
st.markdown("<h3 class='fade-in-up delay-1'>Why Setu AI?</h3>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class='custom-card fade-in-up delay-2' style='margin-bottom: 1rem;'>
        🤖 <strong style="color:#E6E9F0;">Fully agentic, not a chatbot:</strong> Operates proactively in the background.<br><br>
        🛡️ <strong style="color:#E6E9F0;">Explainable reasoning for compliance:</strong> Every decision logs auditable logic.
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='custom-card fade-in-up delay-3' style='margin-bottom: 1rem;'>
        🚦 <strong style="color:#E6E9F0;">Built-in frequency capping:</strong> Prevents notification spam.<br><br>
        🌍 <strong style="color:#E6E9F0;">Multilingual by default:</strong> Engages comfortably in English and Hindi.
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-spacer"></div>', unsafe_allow_html=True)

# 5. Impact Stats with JS Animation
st.markdown("<h3 class='fade-in-up delay-1'>Projected Impact <small style='color:var(--text-muted); font-size:0.6em; font-weight:normal;'>(illustrative projection)</small></h3>", unsafe_allow_html=True)

stats_html = """
<style>
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #E6E9F0; background: transparent; }
    .stat-container { display: flex; justify-content: space-between; gap: 20px; padding: 10px 5px; }
    .stat-card {
        flex: 1;
        background-color: #141B2D;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
        opacity: 0;
        transform: translateY(30px);
        transition: opacity 0.6s cubic-bezier(0.2, 0.8, 0.2, 1), transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1);
    }
    .stat-card.visible { opacity: 1; transform: translateY(0); }
    .stat-value { font-size: 2.8rem; font-weight: 800; color: #1D9E75; margin-bottom: 0.5rem; letter-spacing: -1px; }
    .stat-label { font-size: 1.1rem; font-weight: 600; margin-bottom: 0.5rem; color: #E6E9F0; }
    .stat-sub { font-size: 0.85rem; color: #94A3B8; line-height: 1.4; }
</style>
<div class="stat-container" id="stats">
    <div class="stat-card" style="transition-delay: 0.1s">
        <div class="stat-label">Digital Product Adoption</div>
        <div class="stat-value">↑ <span class="counter" data-target="18">0</span>%</div>
        <div class="stat-sub">Lift across savings, investments, and insurance</div>
    </div>
    <div class="stat-card" style="transition-delay: 0.25s">
        <div class="stat-label">Customer Capacity</div>
        <div class="stat-value"><span class="counter" data-target="15000">0</span>+</div>
        <div class="stat-sub">Engaged in parallel autonomously, every single day</div>
    </div>
    <div class="stat-card" style="transition-delay: 0.4s">
        <div class="stat-label">Marginal Cost</div>
        <div class="stat-value">₹<span class="counter" data-target="0">5</span></div>
        <div class="stat-sub">Cost per proactive engagement via LLM APIs</div>
    </div>
</div>
<script>
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if(entry.isIntersecting) {
                entry.target.classList.add('visible');
                
                const counters = entry.target.querySelectorAll('.counter');
                counters.forEach(counter => {
                    if (counter.dataset.run) return;
                    counter.dataset.run = "true";
                    
                    const target = +counter.dataset.target;
                    if(target === 0) return; // Skip 0
                    
                    const duration = 2000;
                    const increment = target / (duration / 16);
                    let current = 0;
                    
                    const updateCounter = () => {
                        current += increment;
                        if (current < target) {
                            counter.innerText = Math.ceil(current).toLocaleString();
                            requestAnimationFrame(updateCounter);
                        } else {
                            counter.innerText = target.toLocaleString();
                        }
                    };
                    updateCounter();
                });
            }
        });
    }, { threshold: 0.1 });
    
    document.querySelectorAll('.stat-card').forEach(el => observer.observe(el));
</script>
"""
components.html(stats_html, height=220)

st.markdown('<div class="section-spacer"></div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown('<div class="premium-btn fade-in-up delay-1">', unsafe_allow_html=True)
    if st.button("🚀 Experience the Console", type="primary", use_container_width=True, key="footer_cta"):
        st.switch_page("pages/2_👤_Customer_Console.py")
    st.markdown('</div>', unsafe_allow_html=True)
