with open('assets/theme.css', 'a', encoding='utf-8') as f:
    f.write("""
/* Page Transition Fade */
.stApp > header + div {
    animation: fadeIn 0.4s ease forwards;
}

/* Slide Up and Fade In for Results */
.slide-up-fade {
    animation: slideUpFade 0.6s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
}
@keyframes slideUpFade {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Custom Animated Stepper (Console) */
.stepper-container {
    display: flex;
    flex-direction: column;
    gap: 15px;
    padding: 1.5rem;
    background: var(--card-bg);
    border-radius: 14px;
    border: 1px solid var(--border-color);
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
.step-item {
    display: flex;
    align-items: center;
    gap: 12px;
    color: var(--text-muted);
    font-weight: 500;
    transition: all 0.3s ease;
    opacity: 0.5;
}
.step-item.active {
    color: var(--text-light);
    opacity: 1;
}
.step-item.completed {
    color: var(--primary-teal);
    opacity: 1;
}
.step-icon {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #1E293B;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    transition: all 0.3s ease;
}
.step-item.active .step-icon {
    background: var(--primary-blue);
    box-shadow: 0 0 10px rgba(47, 111, 237, 0.5);
    color: white;
}
.step-item.completed .step-icon {
    background: var(--primary-teal);
    color: white;
}
.step-spinner {
    width: 14px;
    height: 14px;
    border: 2px solid rgba(255,255,255,0.3);
    border-top-color: white;
    border-radius: 50%;
    animation: spin 1s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* Animated Progress Bar (Dashboard) */
.custom-progress-container {
    width: 100%;
    height: 12px;
    background: #1E293B;
    border-radius: 999px;
    overflow: hidden;
    margin: 1rem 0;
    box-shadow: inset 0 2px 4px rgba(0,0,0,0.3);
}
.custom-progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #1D9E75, #2F6FED);
    background-size: 200% 100%;
    animation: shimmerProgress 2s infinite linear;
    transition: width 0.4s ease;
    border-radius: 999px;
}
@keyframes shimmerProgress {
    0% { background-position: 100% 0; }
    100% { background-position: -100% 0; }
}

/* Status Dots (Reasoning) */
.status-dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 6px;
}
.dot-real {
    background-color: #34D399;
    box-shadow: 0 0 8px rgba(52, 211, 153, 0.6);
    animation: pulseReal 2s infinite alternate;
}
.dot-mock {
    background-color: #FBBF24;
    box-shadow: 0 0 8px rgba(251, 191, 36, 0.6);
    animation: pulseMock 2s infinite alternate;
}
@keyframes pulseReal { 0% { box-shadow: 0 0 4px #34D399; } 100% { box-shadow: 0 0 12px #34D399; } }
@keyframes pulseMock { 0% { box-shadow: 0 0 4px #FBBF24; } 100% { box-shadow: 0 0 12px #FBBF24; } }

/* Chart and Expander Animations */
div[data-testid="stPlotlyChart"] {
    animation: scaleIn 0.6s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
}
@keyframes scaleIn {
    from { opacity: 0; transform: scale(0.95); }
    to { opacity: 1; transform: scale(1); }
}

div[data-testid="stExpanderDetails"] > div {
    animation: fadeIn 0.4s ease;
}

/* Form controls hover states */
.stSelectbox > div > div { transition: all 0.2s ease; }
.stSelectbox > div > div:hover { border-color: var(--primary-teal); box-shadow: 0 0 8px rgba(29, 158, 117, 0.3); }

/* Running Button Glow */
.running-btn button {
    animation: buttonPulse 1.5s infinite alternate !important;
}
@keyframes buttonPulse {
    0% { box-shadow: 0 0 0 rgba(29, 158, 117, 0.4); transform: scale(1); }
    100% { box-shadow: 0 0 15px rgba(29, 158, 117, 0.8); transform: scale(1.02); }
}
""")
