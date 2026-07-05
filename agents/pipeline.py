import sys
import os
import time
import json
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import db, config, llm_client
from agents import signal_agent, reasoning_agent, personalization_agent, orchestration_agent

# Monkey patch generate to capture exact provider returned
original_generate = llm_client.generate
last_provider = "mock"

def tracked_generate(*args, **kwargs):
    global last_provider
    res = original_generate(*args, **kwargs)
    last_provider = res.get("provider", "mock")
    return res

llm_client.generate = tracked_generate

def log_agent_execution(customer_id, agent_name, input_summary, output_dict, start_time, provider_used):
    latency_ms = int((time.time() - start_time) * 1000)
    
    query = '''
        INSERT INTO agent_logs (
            customer_id, run_timestamp, agent_name, input_summary, output_json, latency_ms, provider_used
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    '''
    
    run_timestamp = datetime.now().isoformat()
    out_json = json.dumps(output_dict)
    
    conn = db.get_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    cursor.execute(query, (customer_id, run_timestamp, agent_name, input_summary, out_json, latency_ms, provider_used))
    conn.commit()
    log_id = cursor.lastrowid
    conn.close()
    
    return log_id

def run_pipeline(customer_id: str) -> dict:
    try:
        global last_provider
        customer_id = int(customer_id)
        
        rows = db.fetch_all("SELECT * FROM customers WHERE customer_id = ?", (customer_id,))
        if not rows:
            return {"error": f"Customer {customer_id} not found"}
            
        customer = rows[0]
        
        result = {
            "customer_id": customer_id,
            "customer_name": customer["name"],
            "logs": {},
            "trace": {}
        }
        
        # 1. Signal Agent
        start = time.time()
        last_provider = "mock"
        signals = signal_agent.detect_signals(customer)
        log_id = log_agent_execution(customer_id, "signal_agent", "Full customer profile", signals, start, last_provider)
        result["logs"]["signal_agent"] = log_id
        result["trace"]["signals"] = signals
        
        # 2. Reasoning Agent
        start = time.time()
        last_provider = "mock"
        decision = reasoning_agent.decide_action(customer, signals)
        provider_used = last_provider if signals else "none (bypassed)"
        log_id = log_agent_execution(customer_id, "reasoning_agent", f"{len(signals)} signals detected", decision, start, provider_used)
        result["logs"]["reasoning_agent"] = log_id
        result["trace"]["decision"] = decision
        
        # 3. Personalization Agent
        start = time.time()
        last_provider = "mock"
        message = personalization_agent.craft_message(customer, decision)
        provider_used = last_provider if decision.get("chosen_action") != "no_action" else "none (bypassed)"
        log_id = log_agent_execution(customer_id, "personalization_agent", f"Action: {decision.get('chosen_action')}", message, start, provider_used)
        result["logs"]["personalization_agent"] = log_id
        result["trace"]["message"] = message
        
        # 4. Orchestration Agent
        start = time.time()
        delivery = orchestration_agent.decide_delivery(customer, message)
        log_id = log_agent_execution(customer_id, "orchestration_agent", f"Message Action: {message.get('action')}", delivery, start, "none (rule-based)")
        result["logs"]["orchestration_agent"] = log_id
        result["trace"]["delivery"] = delivery
        
        return result
    except Exception as e:
        return {"error": f"An unexpected error occurred during pipeline execution: {str(e)}"}
