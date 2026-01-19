import os
from openai import OpenAI
from typing import List

def generate_self_review(notes: List[str]) -> str:
    """
    Generates a performance self-review based on a list of note contents.
    Requires OPENAI_API_KEY environment variable to be set.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Error: OPENAI_API_KEY environment variable is not set. Please set it in a .env file or your shell."

    client = OpenAI(api_key=api_key)

    combined_notes = "\n\n---\n\n".join(notes)
    
    system_prompt = """You are an expert Performance Review Assistant. 
Your goal is to help the user write a high-quality self-review based on their raw notes.
Follow these guidelines:
1. Structure the review using the STAR method (Situation, Task, Action, Result) where appropriate.
2. Highlight key achievements and impact.
3. Maintain a professional, objective, yet persuasive tone.
4. If the notes are sparse, infer reasonable context but do not halluciante specific metrics unless provided.
5. Organize into sections: "Key Achievements", "Areas for Improvement", "Goals".
"""

    user_prompt = f"""Here are my raw notes for the performance period:

{combined_notes}

Please write a structured self-review draft for me."""

    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error communicating with OpenAI: {str(e)}"
