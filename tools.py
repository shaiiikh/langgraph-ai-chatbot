import json

with open("faq_data.json", "r") as f:
    faq_data = json.load(f)

def faq_tool(user_message):
    print("\n========== FAQ tool called ==========")
    user_message_lower = user_message.strip().lower()
    
    # check for car rental keywords
    car_keywords = ["car", "rent", "rental", "drive", "license", "dubai", "tourist", "document", "insurance"]
    if not any(keyword in user_message_lower for keyword in car_keywords):
        print("no car rental keywords found")
        print()
        return None, None
    
    # exact match
    for qa in faq_data:
        if qa.get("question", "").strip().lower() == user_message_lower:
            print()
            return qa.get("answer"), []
    
    # partial match suggestions
    suggestions = set()
    for qa in faq_data:
        question_text = qa.get("question", "").lower()
        for word in user_message_lower.split():
            if word and word in question_text:
                suggestions.add(qa.get("question", ""))
                break
    print()
    if suggestions:
        return None, list(suggestions)
    else:
        return None, None

def search_tool():
    print("\n========== SEARCH tool called ==========")
    print("(searching...)")
    print()
    return "this was a dummy search, haha. sorry, i couldn't find an exact answer."

def human_tool(user_message):
    print("\n========== HUMAN tool called ==========")
    print("=== human escalation ===")
    print(f"this message was escalated for human review: '{user_message}'")
    print("========================")
    print()
    return "i'm sending this to a human agent."

def needs_human_escalation(user_message):
    # abusive language
    abuse_words = ["idiot", "stupid", "hate", "dumb"]
    if any(word in user_message.lower() for word in abuse_words):
        return True
    
    # self-referential
    if "who am i" in user_message.lower():
        return True
    
    # short messages
    message_stripped = user_message.strip()
    if len(message_stripped) < 2:
        if message_stripped.isdigit() or message_stripped in ["ok", "no", "yes", "hi", "a", "i"]:
            return False
        return True
    
    # problematic inputs
    if len(message_stripped) <= 3:
        if len(set(message_stripped)) == 1:  # repeated chars
            return True
        if sum(1 for c in message_stripped if c.isalpha()) == 0:  # no letters
            return True
    
    return False
