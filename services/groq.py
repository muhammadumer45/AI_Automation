from groq import Groq
from config import GROQ_API_KEY

def generate_content(topic):
    if not GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add it to a .env file or set it in PowerShell."
        )

    client = Groq(api_key=GROQ_API_KEY)

    prompt = f"""
    You are a LinkedIn expert.

    Create a viral LinkedIn post:
    - Max 8 lines
    - Strong hook
    - Professional tone
    - 3 hashtags
    - End with question

    Topic: {topic}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
