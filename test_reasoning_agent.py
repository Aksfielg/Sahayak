import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import db
from agents import signal_agent, reasoning_agent

def run_tests():
    print("Testing Reasoning Agent...\n")
    
    customers_to_test = [
        {"id": 1, "desc": "Idle Funds Scenario"},
        {"id": 4, "desc": "EMI Risk Scenario"},
        {"id": 10, "desc": "Well Engaged Scenario"}
    ]
    
    for ct in customers_to_test:
        c_id = ct["id"]
        c_desc = ct["desc"]
        
        customer_rows = db.fetch_all("SELECT * FROM customers WHERE customer_id = ?", (c_id,))
        if not customer_rows:
            print(f"Customer {c_id} not found.")
            continue
            
        customer = customer_rows[0]
        
        print(f"--- Customer {c_id}: {customer['name']} ({c_desc}) ---")
        
        signals = signal_agent.detect_signals(customer)
        print(f"Signals Detected: {[s.get('signal_type') for s in signals] if signals else 'None'}")
        
        decision = reasoning_agent.decide_action(customer, signals)
        
        print(f"=> Chosen Action: {decision.get('chosen_action')}")
        print(f"=> Priority Score: {decision.get('priority_score')}")
        print(f"=> Reasoning: {decision.get('reasoning')}\n")

if __name__ == "__main__":
    run_tests()
