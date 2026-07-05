import json
import random
from datetime import datetime, timedelta
import os
import sys

# Ensure parent directory is in sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from core import db

def generate_and_seed():
    print("Generating synthetic data...")
    
    # Base options
    cities = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Pune", "Kolkata"]
    segments = ["salaried", "self-employed", "student", "senior_citizen"]
    languages = ["english", "hindi"]
    products = ["savings_account", "credit_card", "fd", "mutual_fund", "insurance", "loan"]
    categories = ["groceries", "rent", "emi", "shopping", "travel", "medical", "transfer"]
    
    names = ["Amit Sharma", "Priya Singh", "Rahul Desai", "Sneha Patel", "Vikram Reddy", 
             "Anjali Gupta", "Rohan Mehta", "Neha Joshi", "Suresh Kumar", "Kavita Iyer",
             "Ravi Varma", "Pooja Das", "Arjun Nair", "Aisha Khan", "Manish Tiwari",
             "Ritu Agarwal", "Sanjay Bhat", "Geeta Menon", "Karan Kapoor", "Simran Kaur",
             "Aditya Shah", "Divya Pillai", "Mohit Jain", "Riya Sen", "Deepak Rao"]

    conn = db.get_connection()
    if not conn:
        return
    cursor = conn.cursor()

    for i in range(25):
        name = names[i]
        age = random.randint(18, 70)
        city = random.choice(cities)
        segment = random.choice(segments)
        preferred_language = random.choice(languages)
        app_usage_frequency = random.choice(["daily", "weekly", "rarely"])
        
        # Default initialization
        monthly_salary_credit = random.uniform(20000, 150000)
        savings_balance = random.uniform(10000, 500000)
        savings_balance_trend = [round(savings_balance * random.uniform(0.8, 1.2), 2) for _ in range(6)]
        products_held = ["savings_account"]
        emi_due_date = ""
        emi_amount = 0.0
        emi_status = "on_time"
        life_event_flag = "none"
        last_login_days_ago = random.randint(1, 30)

        # Apply specific scenarios based on index
        if 0 <= i < 3:
            # 1. Idle savings, no investments (no fd, mutual_fund)
            savings_balance = random.uniform(300000, 800000)
            products_held = ["savings_account"]
            if random.random() > 0.5:
                products_held.append("credit_card")
                
        elif 3 <= i < 5:
            # 2. EMI due within 3 days and low balance
            savings_balance = random.uniform(1000, 5000)
            products_held = ["savings_account", "loan"]
            emi_amount = random.uniform(10000, 20000)
            due_date = datetime.now() + timedelta(days=random.randint(1, 3))
            emi_due_date = due_date.strftime("%Y-%m-%d")
            emi_status = "at_risk"
            
        elif 5 <= i < 7:
            # 3. Recent large deposit, no insurance
            products_held = ["savings_account", "fd"]
            life_event_flag = "large_deposit"
            savings_balance = random.uniform(500000, 1000000)
            
        elif 7 <= i < 9:
            # 4. Dormant
            last_login_days_ago = random.randint(65, 120)
            app_usage_frequency = "rarely"
            
        elif 9 <= i < 11:
            # 5. Well-engaged
            last_login_days_ago = random.randint(0, 2)
            app_usage_frequency = "daily"
            savings_balance = random.uniform(100000, 300000)
            products_held = ["savings_account", "credit_card", "fd", "mutual_fund", "insurance"]
            
        else:
            # Random realistic
            num_products = random.randint(1, 4)
            products_held = random.sample(products, num_products)
            if "savings_account" not in products_held:
                products_held.append("savings_account")
            if "loan" in products_held:
                emi_amount = random.uniform(5000, 30000)
                due_date = datetime.now() + timedelta(days=random.randint(1, 28))
                emi_due_date = due_date.strftime("%Y-%m-%d")

        # Insert customer
        query = '''
            INSERT INTO customers (
                name, age, city, segment, preferred_language, monthly_salary_credit,
                savings_balance, savings_balance_trend, products_held, emi_due_date,
                emi_amount, emi_status, life_event_flag, last_login_days_ago, app_usage_frequency
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''
        params = (
            name, age, city, segment, preferred_language, round(monthly_salary_credit, 2),
            round(savings_balance, 2), json.dumps(savings_balance_trend), json.dumps(products_held),
            emi_due_date, round(emi_amount, 2), emi_status, life_event_flag, last_login_days_ago, app_usage_frequency
        )
        
        cursor.execute(query, params)
        customer_id = cursor.lastrowid
        
        # Generate transactions (90 days)
        num_transactions = random.randint(30, 90)
        for _ in range(num_transactions):
            tx_date = datetime.now() - timedelta(days=random.randint(0, 90))
            cat = random.choice(categories)
            if cat == "rent":
                amt = random.uniform(10000, 30000)
            elif cat == "emi":
                amt = emi_amount if emi_amount > 0 else random.uniform(5000, 15000)
            else:
                amt = random.uniform(100, 5000)
                
            cursor.execute('''
                INSERT INTO transactions (customer_id, date, category, amount)
                VALUES (?, ?, ?, ?)
            ''', (customer_id, tx_date.strftime("%Y-%m-%d"), cat, round(amt, 2)))
        
    conn.commit()
    conn.close()
    print("Synthetic data generation complete. Seeded 25 customers and their transactions.")

if __name__ == "__main__":
    generate_and_seed()
