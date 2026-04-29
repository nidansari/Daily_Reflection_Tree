import ollama

# Input Guardrails
def validate_input(user_input):
    if len(user_input) > 300:
        return "Input too long"
    return user_input.strip()


# AI Reflection using local LLM
def ai_reflection(user_input):
    
    prompt = f"""
    You are a mental wellness assistant.

    Rules:
    - Do not give harmful advice
    - Be supportive but realistic
    - Keep response under 100 words
    - Do not hallucinate facts
    - Give practical suggestions
    - Output strictly in this format:

    Reflection:
    Suggestion:
    Encouragement:

    User Input: {user_input}
    """

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


# Output Guardrails
def safe_output(output):
    banned_words = ["violence", "harm"]
    for word in banned_words:
        if word in output.lower():
            return "Response filtered for safety"
    return output


# Fallback (Deterministic)
def fallback_response():
    return """Reflection: You seem to be having a difficult day.
Suggestion: Try focusing on one small task at a time.
Encouragement: Tomorrow is a fresh start, you can improve step by step."""


# Main Agent
def run_agent(user_input):
    
    validated = validate_input(user_input)

    if validated == "Input too long":
        return validated

    try:
        ai_output = ai_reflection(validated)
        return safe_output(ai_output)

    except Exception:
        return fallback_response()


if __name__ == "__main__":
    user_input = input("Describe your day: ")
    result = run_agent(user_input)
    print("\nResult:\n", result)