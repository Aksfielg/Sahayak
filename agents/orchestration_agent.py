import sys
import os
import json
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from core import db

def decide_delivery(customer: dict, message: dict) -> dict:
    """
    Deterministically decides the delivery channel and timing for a message.
    Enforces frequency caps using DB logs.
    """
    if message.get("action") == "no_action":
        return {
            "deferred": True,
            "reason": "No action warranted",
            "channel": None,
            "send_time": None
        }

    # 1. Query agent_logs to count nudges in the last 7 days
    customer_id = customer.get("customer_id")
    seven_days_ago = (datetime.now() - timedelta(days=7)).isoformat()
    
    logs = db.fetch_all(
        "SELECT * FROM agent_logs WHERE customer_id = ? AND agent_name = 'orchestration_agent' AND run_timestamp >= ?",
        (customer_id, seven_days_ago)
    )
    
    nudge_count = 0
    for log in logs:
        try:
            out_json = json.loads(log["output_json"])
            # If a previous orchestration didn't defer, it was a nudge
            if not out_json.get("deferred", True):
                nudge_count += 1
        except Exception:
            pass

    # 2. Enforce frequency cap (Max 2 nudges per week)
    if nudge_count >= 2:
        return {
            "deferred": True,
            "reason": "Frequency cap reached — customer already engaged twice this week",
            "channel": None,
            "send_time": None
        }

    # 3. Decide channel and send_time based on app_usage_frequency
    usage = customer.get("app_usage_frequency", "rarely").lower()
    
    if usage == "daily":
        channel = "in_app_card"
        send_time = "18:00 (Evening)" 
    elif usage == "weekly":
        channel = "push_notification"
        send_time = "13:00 (Lunchtime)"
    else: 
        channel = "sms_or_whatsapp"
        send_time = "10:30 (Late Morning)"
        
    return {
        "deferred": False,
        "reason": None,
        "channel": channel,
        "send_time": send_time
    }
