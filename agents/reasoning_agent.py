import json
from core import llm_client

ACTION_CATALOG = [
    "suggest_fd", 
    "suggest_mutual_fund", 
    "suggest_insurance", 
    "emi_reminder", 
    "reengagement_nudge", 
    "no_action"
]

def decide_action(customer: dict, signals: list[dict]) -> dict:
    """
    Decides the best action based on customer profile and detected signals.
    """
    # Fast path: If no signals detected, do not spend LLM calls.
    if not signals:
        return {
            "chosen_action": "no_action",
            "reasoning": "No signals were detected for this customer. Skipping LLM call and proceeding with no action.",
            "priority_score": 0
        }

    system_prompt = f"""You are a banking decision-making agent. Your job is to select the BEST single action to take for a customer, based on their profile and detected behavioral signals.

You MUST choose exactly one action from the following catalog:
{json.dumps(ACTION_CATALOG)}

If multiple signals exist, choose the one with the highest urgency and impact.
If nothing warrants intervention (or if the signals are false positives), you must choose "no_action".

You must return ONLY a JSON object with:
- "chosen_action": string (must exactly match one of the catalog values)
- "reasoning": string (a short, human-auditable chain-of-thought explanation, 2-3 sentences, explaining to a compliance reviewer exactly why this decision was made)
- "priority_score": integer (0 to 100, where 100 is highest priority)"""

    prompt = f"""Customer Profile:
{json.dumps(customer, indent=2)}

Detected Signals:
{json.dumps(signals, indent=2)}"""

    result = llm_client.generate(prompt=prompt, system=system_prompt, json_mode=True)
    
    response_data = result.get("response", {})
    
    if not isinstance(response_data, dict):
        response_data = {}
        
    chosen_action = response_data.get("chosen_action", "")
    
    # Fallback/validation logic
    if chosen_action not in ACTION_CATALOG:
        print(f"WARNING: LLM returned invalid action '{chosen_action}'. Defaulting to 'no_action'.")
        return {
            "chosen_action": "no_action",
            "reasoning": response_data.get("reasoning", "Fallback due to invalid action from LLM."),
            "priority_score": 0
        }
        
    return response_data
