from core import llm_client

def craft_message(customer: dict, decision: dict) -> dict:
    """
    Drafts an engaging, non-pushy message based on the decided action.
    """
    if decision.get("chosen_action") == "no_action":
        return {
            "message_en": "",
            "message_hi": "",
            "action": "no_action"
        }
        
    system_prompt = """You are a polite, non-pushy communications agent for an Indian bank. Your job is to draft a short engagement message based on a provided action and reasoning.
    
Constraints:
- Address the customer by name where natural (e.g. "Hi {customer_name}").
- Reference the specific reason for the message naturally, without sounding like a hard sell.
- Never use dark patterns, false urgency, or guilt language. 
- The tone should be warm and imply they can ignore or opt out if they prefer.
- Keep the message UNDER 300 characters. This is for SMS/Push notification.
- Produce exactly two versions of the message: one in English, one in Hindi.

Format your output exactly like this:
ENGLISH: <your english message here>
HINDI: <your hindi message here>"""

    prompt = f"""Customer Name: {customer.get('name', '')}
Action to take: {decision.get('chosen_action')}
Reasoning: {decision.get('reasoning')}"""

    result = llm_client.generate(prompt=prompt, system=system_prompt, json_mode=False)
    raw_response = result.get("response", "")
    
    # Parse the delimited output
    msg_en = ""
    msg_hi = ""
    
    for line in raw_response.split('\n'):
        if line.startswith('ENGLISH:'):
            msg_en = line.replace('ENGLISH:', '').strip()
        elif line.startswith('HINDI:'):
            msg_hi = line.replace('HINDI:', '').strip()
            
    # Fallback if parsing fails (in case model ignores formatting instructions)
    if not msg_en and not msg_hi:
        msg_en = raw_response.strip()

    return {
        "message_en": msg_en,
        "message_hi": msg_hi,
        "action": decision.get("chosen_action")
    }
