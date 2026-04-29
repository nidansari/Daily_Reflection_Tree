# Daily Reflection Decision Tree

## Overview
This project implements a deterministic decision tree for daily self-reflection based on three key inputs: mood, productivity, and stress level. The system produces consistent and predictable outputs using rule-based logic.

## Objective
The objective of this assignment is to design a structured decision-making system that:
- Provides meaningful daily reflection
- Ensures deterministic behavior (same input produces same output)
- Applies guardrails to prevent invalid inputs and improve reliability

## Approach

### Deterministic Design
The system is implemented using nested conditional statements. Each combination of inputs maps to a predefined output, ensuring:
- No randomness
- No dependency on external systems
- Full control over responses

### Inputs
- Mood: Good / Okay / Bad
- Productivity: High / Medium / Low
- Stress: High / Low

### Output
A reflection message based on the combination of inputs.

## Guardrails Implementation

### Input Validation
The system validates user inputs against predefined categories:
- Invalid mood, productivity, or stress values are handled explicitly
- Prevents unexpected or undefined behavior

### Input Normalization
User inputs are normalized using string capitalization to handle variations such as:
- "good", "GOOD", "Good"

### Controlled Output
- All outputs are predefined
- No dynamic or AI-generated responses are used
- Eliminates hallucination risk

## Example

Input:
Mood = Good  
Productivity = High  
Stress = Low  

Output:
You had a great and productive day. Keep maintaining this consistency!

## How to Run

1. Activate your virtual environment:
denv\Scripts\activate

2. Run the program:
python main.py

3. Provide inputs when prompted:
- Enter mood
- Enter productivity
- Enter stress level

## Project Structure
daily_reflection_tree/
│── main.py
│── README.md

## Key Characteristics
- Deterministic and predictable system
- Rule-based decision logic
- Input validation and normalization
- No reliance on AI for decision-making

## Limitations
- Limited flexibility compared to AI-based systems
- Fixed responses based on predefined rules

## Future Scope
- Integration with an AI-based agent for natural language input
- User interface for improved interaction
- Personalization based on historical data

### Part B

# AI Reflection Agent (Local LLM Based)

## Overview
This project implements an AI-powered reflection agent using a local language model. The system generates structured reflections, suggestions, and encouragement based on user input.

## Objective
- Build an AI agent without relying on paid APIs
- Ensure safe and controlled responses using guardrails
- Combine flexibility of AI with reliability of fallback logic

## Architecture
User Input → Validation → Local LLM → Output Filtering → Final Response

## Technology Used
- Python
- Ollama (Local LLM runtime)
- LLaMA 3 model

## Features
- Works without internet after model download
- No API cost
- Structured output (Reflection, Suggestion, Encouragement)
- Input and output guardrails implemented
- Fallback deterministic response for reliability

## Guardrails

### Input Guardrails
- Limits input length
- Removes unnecessary whitespace

### Prompt Guardrails
- Restricts harmful advice
- Enforces structured output
- Limits response size

### Output Guardrails
- Filters unsafe or restricted words

## Fallback Mechanism
If the AI model fails, a predefined deterministic response is returned to ensure system reliability.

## Installation

1. Install Ollama from:
   https://ollama.com

2. Pull the model:
   ollama run llama3

3. Install Python dependency:
   pip install ollama

## How to Run

python main.py

## Example

Input:
"I feel stressed and unproductive today"

Output:
Reflection: You seem to have had a challenging day...
Suggestion: Break tasks into smaller steps...
Encouragement: You can improve gradually, stay consistent...

## Advantages
- No dependency on paid APIs
- Reduced hallucination through controlled prompts
- Reliable due to fallback mechanism

## Author
Nida Ansari