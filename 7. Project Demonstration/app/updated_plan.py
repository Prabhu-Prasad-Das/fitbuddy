import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def update_workout_plan(original_plan: str, feedback: str):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    prompt = f"""Update this workout plan based on user feedback:

ORIGINAL PLAN:
{original_plan}

USER FEEDBACK:
{feedback}

Generate an updated 7-day plan incorporating the feedback while maintaining structure and effectiveness."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a professional fitness trainer updating workout plans based on client feedback."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    
    return response.choices[0].message.content
