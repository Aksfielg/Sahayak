import sys
import os
import json

# Fix Windows console unicode printing
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import db
from agents import signal_agent, reasoning_agent, personalization_agent

def run_tests():
    print("Testing Personalization Agent...\n")
    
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
        decision = reasoning_agent.decide_action(customer, signals)
        
        print(f"Chosen Action: {decision.get('chosen_action')}")
        
        message_result = personalization_agent.craft_message(customer, decision)
        
        en = message_result.get('message_en', '')
        hi = message_result.get('message_hi', '')
        
        if decision.get('chosen_action') == "no_action":
            print("=> Output: No message needed.")
        else:
            print(f"=> EN ({len(en)} chars): {en}")
            print(f"=> HI ({len(hi)} chars): {hi}")
            
            if len(en) > 300 or len(hi) > 300:
                print("WARNING: Message length exceeded 300 characters constraint!")
        print("\n")

if __name__ == "__main__":
    run_tests()
