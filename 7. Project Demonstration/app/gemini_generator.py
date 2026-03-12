import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def generate_workout_gemini(goal: str, intensity: str, age: int, weight: int):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    prompt = f"""Generate a personalized 7-day workout plan for:
- Goal: {goal}
- Intensity: {intensity}
- Age: {age}
- Weight: {weight}kg

Format each day as:
Day X: [Focus Area]
- Warm-up: [5-10 mins activity]
- Main Workout:
  • Exercise 1: [sets x reps]
  • Exercise 2: [sets x reps]
  • Exercise 3: [sets x reps]
- Cooldown: [activity]

Keep it structured, practical, and goal-oriented."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional fitness trainer creating personalized workout plans."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    
    return response.choices[0].message.content
