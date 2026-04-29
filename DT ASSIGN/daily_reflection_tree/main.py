# using if-else rule-based function and validating manually.

def daily_reflection(mood, productivity, stress):
    
    # Guardrails inside function
    valid_moods = ["Good", "Okay", "Bad"]
    valid_productivity = ["High", "Medium", "Low"]
    valid_stress = ["High", "Low"]

    if mood not in valid_moods:
        return "Invalid mood input"
    if productivity not in valid_productivity:
        return "Invalid productivity input"
    if stress not in valid_stress:
        return "Invalid stress input"
    
    # Decision Tree Logic
    if mood == "Good":
        if productivity == "High":
            return "You had a great and productive day. Keep maintaining this consistency!"
        else:
            return "Your mood was good, but try to improve your focus and productivity."

    elif mood == "Okay":
        if stress == "High":
            return "You seem stressed. Take breaks and manage your stress better."
        else:
            return "It was an average day. Try to improve your productivity gradually."

    elif mood == "Bad":
        if stress == "High":
            return "You had a tough day. Focus on rest and mental well-being."
        else:
            return "Low mood detected. Try achieving small wins to feel better."
        

if __name__ == "__main__":
    mood = input("Enter mood (Good/Okay/Bad): ").capitalize()
    productivity = input("Enter productivity (High/Medium/Low): ").capitalize()
    stress = input("Enter stress (High/Low): ").capitalize()

    result = daily_reflection(mood, productivity, stress)
    print("\nResult:", result)