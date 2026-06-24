from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def generate_content(topic):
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