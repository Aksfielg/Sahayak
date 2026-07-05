import json
from core import llm_client

def detect_signals(customer: dict) -> list[dict]:
    """
    Analyzes customer data and returns a list of detected signals (opportunities/risks).
    """
    system_prompt = """You are a banking behavior analyst AI. Your job is to review a customer's banking profile and detect actionable signals (risks, opportunities, or life events).
    
You must return a JSON list of signal objects. Each object must have:
- "signal_type": string (e.g., "idle_funds", "emi_risk", "life_event_opportunity", "dormant_customer", "well_engaged")
- "confidence": float between 0 and 1
- "evidence": string (a plain-English sentence citing the actual numbers/data from this specific customer's data - do not be generic)
- "urgency": string ("low", "medium", "high")

CRITICAL: If the customer is already well-engaged (healthy balance, uses the app frequently, has good product coverage) and there is nothing meaningful to flag, you MUST return an empty list: []
Do not invent signals if none are needed."""

    prompt = f"""Please analyze the following customer data and extract signals:

Customer Data:
{json.dumps(customer, indent=2)}"""

    result = llm_client.generate(prompt=prompt, system=system_prompt, json_mode=True)
    
    response_data = result.get("response", [])
    
    # Ensure it's a list
    if not isinstance(response_data, list):
        if isinstance(response_data, dict) and "signal_type" in response_data:
            return [response_data]
        elif isinstance(response_data, dict) and "mock_key" in response_data:
            return [] # Unrecognized mock fallback returns empty
        return []
        
    return response_data
