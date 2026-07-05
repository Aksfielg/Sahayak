import json
from core import config

def _call_groq(prompt: str, system: str = "") -> str:
    import groq
    client = groq.Groq(api_key=config.GROQ_API_KEY)
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
    )
    return response.choices[0].message.content

def _call_gemini(prompt: str, system: str = "") -> str:
    import google.generativeai as genai
    genai.configure(api_key=config.GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-2.0-flash', system_instruction=system if system else None)
    response = model.generate_content(prompt)
    return response.text

def generate(prompt: str, system: str = "", json_mode: bool = False) -> dict:
    """
    Generates a response from the LLM.
    Returns a dictionary:
    {
        "response": str (or dict if json_mode parsed successfully),
        "provider": str ("mock", "groq", "gemini", "error")
    }
    """
    if config.MOCK_MODE:
        if json_mode:
            # Simple heuristic based on prompt and system content
            prompt_lower = (prompt + " " + (system or "")).lower()
            
            # REASONING AGENT MOCKS
            if "priority_score" in prompt_lower:
                if "emi_risk" in prompt_lower:
                    mock_response = '{"chosen_action": "emi_reminder", "reasoning": "The customer has an upcoming EMI but a low account balance. Reminding them to fund the account mitigates default risk and helps them avoid late fees.", "priority_score": 95}'
                elif "idle_funds" in prompt_lower:
                    mock_response = '{"chosen_action": "suggest_mutual_fund", "reasoning": "High idle balance with no investments indicates lost yield. Recommending mutual funds aligns with long-term wealth growth.", "priority_score": 70}'
                elif "dormant_customer" in prompt_lower:
                    mock_response = '{"chosen_action": "reengagement_nudge", "reasoning": "Customer has been inactive for over 60 days. A personalized check-in could restore engagement.", "priority_score": 65}'
                elif "life_event_opportunity" in prompt_lower:
                    mock_response = '{"chosen_action": "suggest_insurance", "reasoning": "The recent large deposit suggests a liquidity event. Wealth protection via insurance is a suitable next step.", "priority_score": 80}'
                else:
                    mock_response = '{"chosen_action": "no_action", "reasoning": "No actionable signals present. The customer does not require intervention at this time.", "priority_score": 0}'
            
            # SIGNAL AGENT MOCKS
            elif "at_risk" in prompt_lower:
                mock_response = '[{"signal_type": "emi_risk", "confidence": 0.95, "evidence": "Customer has an EMI due shortly but current savings balance is only around Rs. 2000.", "urgency": "high"}]'
            elif "large_deposit" in prompt_lower:
                mock_response = '[{"signal_type": "life_event_opportunity", "confidence": 0.85, "evidence": "Customer recently received a large one-time deposit, increasing balance significantly.", "urgency": "medium"}]'
            elif "rarely" in prompt_lower:
                mock_response = '[{"signal_type": "dormant_customer", "confidence": 0.9, "evidence": "Customer has not logged in for over 65 days.", "urgency": "medium"}]'
            elif "mutual_fund" in prompt_lower and "insurance" in prompt_lower:
                mock_response = '[]'  # Well-engaged
            elif "savings_account" in prompt_lower and "fd" not in prompt_lower and "mutual_fund" not in prompt_lower:
                mock_response = '[{"signal_type": "idle_funds", "confidence": 0.88, "evidence": "Customer holds over Rs. 300,000 in savings but has no investment products.", "urgency": "medium"}]'
            else:
                mock_response = '{"mock_key": "mock_value", "message": "This is a placeholder mock response."}'
                
            try:
                return {"response": json.loads(mock_response), "provider": "mock"}
            except json.JSONDecodeError:
                pass
        else:
            # Non-JSON mock logic (Personalization Agent)
            prompt_lower = (prompt + " " + (system or "")).lower()
            if "300 characters" in prompt_lower and "hindi" in prompt_lower:
                name = "there"
                for line in prompt.split('\n'):
                    if line.startswith("Customer Name:"):
                        name = line.replace("Customer Name:", "").strip()
                        break
                        
                if "emi_reminder" in prompt_lower or "emi_risk" in prompt_lower:
                    mock_response = f"ENGLISH: Hi {name}! Just a gentle reminder about your upcoming EMI. Please ensure your account has sufficient balance to avoid any late fees. Reach out if you need assistance.\nHINDI: नमस्ते {name}! आपके आगामी ईएमआई के बारे में याद दिलाना चाहते थे। कृपया लेट फीस से बचने के लिए खाते में पर्याप्त शेष राशि सुनिश्चित करें।"
                elif "reengagement_nudge" in prompt_lower or "dormant" in prompt_lower:
                    mock_response = f"ENGLISH: Hello {name}! We haven't seen you around recently. We're here whenever you're ready to check out the new features on our app. Have a great day!\nHINDI: नमस्ते {name}! हमने आपको हाल ही में नहीं देखा है। जब भी आप हमारे ऐप पर नई सुविधाएँ देखने के लिए तैयार हों, हम यहाँ हैं। आपका दिन शुभ हो!"
                elif "suggest_fd" in prompt_lower or "suggest_mutual_fund" in prompt_lower or "idle_funds" in prompt_lower:
                    mock_response = f"ENGLISH: Hi {name}! We noticed you have some idle funds. Whenever you're ready, explore our FD or Mutual Fund options to help your savings grow safely. No rush at all.\nHINDI: नमस्ते {name}! हमने देखा कि आपके पास कुछ खाली फंड हैं। अपनी बचत को सुरक्षित रूप से बढ़ाने के लिए हमारे FD या म्यूचुअल फंड विकल्पों को देखें। कोई जल्दी नहीं है।"
                elif "suggest_insurance" in prompt_lower or "life_event" in prompt_lower:
                    mock_response = f"ENGLISH: Hello {name}! We hope you're doing well. If you're looking to protect your recent savings, our insurance plans might be worth exploring. Take your time deciding.\nHINDI: नमस्ते {name}! हमें उम्मीद है कि आप अच्छे होंगे। यदि आप अपनी हालिया बचत की रक्षा करना चाहते हैं, तो हमारी बीमा योजनाएँ देखने लायक हो सकती हैं।"
                else:
                    mock_response = f"ENGLISH: Hello {name}! We are always here to help you with your banking needs. Have a wonderful day.\nHINDI: नमस्ते {name}! हम आपकी बैंकिंग जरूरतों में आपकी मदद करने के लिए हमेशा यहाँ हैं।"
                return {"response": mock_response, "provider": "mock"}
        
        return {"response": "MOCK RESPONSE: This is a placeholder mock response.", "provider": "mock"}

    primary = config.LLM_PROVIDER
    secondary = "gemini" if primary == "groq" else "groq"
    
    providers = [primary, secondary]
    
    # Instruct model for JSON mode if requested
    if json_mode:
        json_instruction = "IMPORTANT: You must return ONLY valid JSON. Do not include markdown formatting or any other text."
        if system:
            system += f"\n\n{json_instruction}"
        else:
            system = json_instruction

    for provider in providers:
        try:
            if provider == "groq":
                response_text = _call_groq(prompt, system)
            elif provider == "gemini":
                response_text = _call_gemini(prompt, system)
            else:
                continue

            if json_mode:
                try:
                    # Clean up markdown block if present
                    clean_text = response_text.strip()
                    if clean_text.startswith("```json"):
                        clean_text = clean_text[7:]
                    elif clean_text.startswith("```"):
                        clean_text = clean_text[3:]
                    if clean_text.endswith("```"):
                        clean_text = clean_text[:-3]
                    clean_text = clean_text.strip()
                    
                    parsed = json.loads(clean_text)
                    return {"response": parsed, "provider": provider}
                except json.JSONDecodeError:
                    # Retry once with correction
                    retry_prompt = prompt + f"\n\nYour previous response was not valid JSON. Please provide ONLY valid JSON. Previous output:\n{response_text}"
                    if provider == "groq":
                        response_text = _call_groq(retry_prompt, system)
                    elif provider == "gemini":
                        response_text = _call_gemini(retry_prompt, system)
                    
                    clean_text = response_text.strip()
                    if clean_text.startswith("```json"):
                        clean_text = clean_text[7:]
                    elif clean_text.startswith("```"):
                        clean_text = clean_text[3:]
                    if clean_text.endswith("```"):
                        clean_text = clean_text[:-3]
                    clean_text = clean_text.strip()
                    
                    parsed = json.loads(clean_text)
                    return {"response": parsed, "provider": provider}

            return {"response": response_text, "provider": provider}

        except Exception as e:
            last_error = e
            print(f"Error calling {provider}: {e}")
            continue
            
    print(f"WARNING: All LLM providers failed. Falling back to mock. Last error: {last_error}")
    if json_mode:
        mock = get_mock_response(prompt, system, True)
        return {"response": json.loads(mock) if isinstance(mock, str) else mock, "provider": "mock_fallback"}
    
    mock = get_mock_response(prompt, system, False)
    return {"response": mock, "provider": "mock_fallback"}
