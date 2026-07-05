import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import db
from agents import signal_agent

def run_tests():
    print("Testing Signal Agent...\n")
    
    # ID 1: Idle funds (from generation script index 0)
    # ID 4: EMI risk (index 3)
    # ID 10: Well engaged (index 9)
    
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
        print(f"Balance: Rs.{customer['savings_balance']}")
        print(f"Products: {customer['products_held']}")
        print(f"App Usage: {customer['app_usage_frequency']}")
        print(f"EMI Status: {customer['emi_status']}")
        
        signals = signal_agent.detect_signals(customer)
        
        if not signals:
            print("=> Detected Signals: [] (No signals needed)")
        else:
            for s in signals:
                print(f"=> Detected Signal: {s.get('signal_type')} | Urgency: {s.get('urgency')} | Confidence: {s.get('confidence')}")
                print(f"   Evidence: {s.get('evidence')}")
        print("\n")

if __name__ == "__main__":
    run_tests()
