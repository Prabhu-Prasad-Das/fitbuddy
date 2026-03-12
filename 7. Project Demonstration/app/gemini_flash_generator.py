import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def generate_nutrition_tip_with_flash(goal: str):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    prompt = f"""Provide a concise, practical nutrition tip for someone with the fitness goal: {goal}.
Keep it under 100 words, actionable, and specific."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a nutrition expert providing practical dietary advice."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=200
    )
    
    return response.choices[0].message.content
