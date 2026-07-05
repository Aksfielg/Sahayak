# 🏦 Setu AI
**Agentic AI that engages every banking customer, proactively — before they have to ask.**

![Setu AI](https://img.shields.io/badge/Status-Hackathon_Ready-success?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge) ![Streamlit](https://img.shields.io/badge/Streamlit-Native_Dark-FF4B4B?style=for-the-badge) ![LLM](https://img.shields.io/badge/LLM-Groq%20%7C%20Gemini-black?style=for-the-badge)

Setu AI is an autonomous, proactive customer engagement platform designed for modern banking. It replaces static, rule-based marketing spam with a fully autonomous **Multi-Agent Pipeline** that detects subtle behavioral signals, reasons about compliance, crafts hyper-personalized messaging, and orchestrates delivery natively.

---

## 👨‍⚖️ For Judges: Quickstart with Zero Setup

We know you're busy! Setu AI is built to run instantly without requiring API keys or complex setups. It features a built-in **Offline Mock Mode** that simulates the entire LLM pipeline locally.

**Run it in 3 steps:**
1. Clone the repository and install dependencies: `pip install -r requirements.txt`
2. Ensure `.env` has `MOCK_MODE=true` (this is the default fallback if no keys are found).
3. Run the app: `streamlit run app.py`

*Note: You can instantly switch to live APIs by changing `MOCK_MODE=false` in the `.env` file and providing Groq/Gemini keys.*

---

## 🌟 Key Features

### 1. The 4-Agent Autonomous Pipeline
Setu AI doesn't rely on a single prompt. It utilizes four specialized agents working in sequence to ensure high-quality, compliant engagement:
* 📡 **Signal Agent:** Continuously monitors transaction histories, balances, and app usage to detect behavioral signals (e.g., Idle Funds, EMI Risk, Life Events).
* 🧠 **Reasoning Agent:** Maps detected signals against a strict, compliant action catalog to determine the next best action (or appropriately decides to take no action at all).
* ✍️ **Personalization Agent:** Drafts warm, non-pushy, and highly personalized messages in both English and Hindi.
* 🚦 **Orchestration Agent:** Determines the optimal delivery channel (Push, SMS, In-App) and enforces strict frequency capping.

### 2. Premium User Experience
* **Customer Console:** A sleek, interactive UI to manually trigger the pipeline for specific customers and view the resulting engagement plan, complete with mobile UI mockups.
* **Agent Traceability:** A dedicated reasoning page providing full explainability. See exactly what each agent processed, latency metrics, and API provider details (Live vs Mock). 
* **Impact Dashboard:** A high-level analytics view featuring Plotly-driven visualizations of agent decisions, funnel projections, and spam suppression metrics. Includes a "Batch Simulate" function to run the pipeline across the entire synthetic database.
* **Custom Dark Theme:** A fully unified, high-contrast fintech dark theme featuring CSS/JS micro-animations, glowing elements, and responsive hover states.

### 3. Responsible AI & Compliance Built-In
* **Zero Dark Patterns:** The personalization agent is strictly prompted to avoid false urgency or pushy language.
* **Frequency Capping:** The orchestration agent tracks engagement history via SQLite and automatically suppresses outgoing messages if a customer has been contacted too frequently.
* **Auditable Logic:** Every decision outputs a plain-English, chain-of-thought rationale designed for compliance officers to audit.

---

## 🛠️ Tech Stack

* **Frontend:** [Streamlit](https://streamlit.io/) (with heavy custom CSS/JS for native dark mode and animations)
* **Backend Pipeline:** Python 3
* **Database:** SQLite3 (`setu.db` with synthetic data generation)
* **Visualization:** Plotly Express
* **LLM Integration:** Groq (Llama-3) & Google Gemini APIs via custom routing client

---

## ⚙️ Installation & Setup (For Developers)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/setu-ai.git
   cd setu-ai
   ```

2. **Create a virtual environment & install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate # Or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Rename `.env.example` to `.env` and configure your API keys:
   ```env
   LLM_PROVIDER=groq
   GROQ_API_KEY=your_groq_key_here
   GEMINI_API_KEY=your_gemini_key_here
   MOCK_MODE=false
   ```
   *If `MOCK_MODE=true`, the app will bypass API calls and use deterministic local fallbacks for demonstration.*

4. **Generate Synthetic Data**
   Run the seeder to populate the SQLite database with 20 diverse synthetic customer profiles:
   ```bash
   python data/generate_synthetic_data.py
   ```

5. **Launch the Application**
   ```bash
   streamlit run app.py
   ```

---

## 🔮 Roadmap
* **Real-time Event Triggers:** Moving from batch/on-demand processing to Kafka-driven real-time streaming.
* **A/B Testing Framework:** Allowing the Personalization Agent to test multiple tones and learn from real conversion rates.
* **Core Banking API Integration:** Connecting the SQLite schema to mock core banking systems (e.g., Temenos, Finacle).

---
*Built for the 2026 Future of Banking Hackathon.*

**Tags:** `#ai` `#agents` `#fintech` `#streamlit` `#python` `#llm` `#hackathon` `#banking`
