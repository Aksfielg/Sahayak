import sys
import os
import json
import time

# Fix Windows console unicode printing
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(__file__))

from core import db
from agents import pipeline

def run_tests():
    print("Testing Full Agentic Pipeline & Orchestration...\n")
    
    # Run the pipeline for a variety of customers
    # We run customer 4 three times to test the frequency cap enforcement!
    test_ids = [4, 4, 4, 1, 10]
    
    for idx, c_id in enumerate(test_ids):
        print(f"==================================================")
        print(f"Run {idx+1} | Running pipeline for Customer ID: {c_id}")
        
        result = pipeline.run_pipeline(c_id)
        
        if "error" in result:
            print(result["error"])
            continue
            
        print(f"Customer Name: {result['customer_name']}")
        
        print("\n--- TRACE ---")
        trace = result['trace']
        print(f"Signals: {json.dumps([s.get('signal_type') for s in trace['signals']] if trace['signals'] else [], indent=2)}")
        print(f"Decision: {trace['decision'].get('chosen_action')} (Priority: {trace['decision'].get('priority_score')})")
        print(f"Message (EN): {trace['message'].get('message_en')}")
        print(f"Delivery: {json.dumps(trace['delivery'], indent=2)}")
        
        print("\n--- DB LOGS RECORDED ---")
        logs = db.fetch_all("SELECT agent_name, latency_ms, provider_used FROM agent_logs WHERE customer_id = ? ORDER BY log_id DESC LIMIT 4", (c_id,))
        # fetch_all returns them in desc order, reverse to show execution order
        for log in reversed(logs):
            print(f"{log['agent_name']}: {log['latency_ms']}ms | Provider: {log['provider_used']}")
            
        print(f"==================================================\n")
        time.sleep(0.2) # tiny sleep to ensure timestamps are perfectly sequential
        
if __name__ == "__main__":
    run_tests()
