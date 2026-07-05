import sys
import os

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import db

def test():
    print("\n--- Testing Customer Data ---")
    customers = db.fetch_all("SELECT * FROM customers")
    if not customers:
        print("No customers found! Seeding might have failed.")
        return
        
    for i, c in enumerate(customers):
        print(f"[{i+1}] {c['name']} (Segment: {c['segment']}) - Bal: Rs.{c['savings_balance']} - Products: {c['products_held']} - Event: {c['life_event_flag']}")
        
    print(f"\nTotal Customers: {len(customers)}")
    
    tx_count = db.fetch_all("SELECT COUNT(*) as count FROM transactions")[0]['count']
    print(f"Total Transactions: {tx_count}")

if __name__ == "__main__":
    test()
