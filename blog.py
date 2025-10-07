OPENAI_API_KEY=your_real_api_key_here
# blog_generator.py
# Python 3.10 • python-dotenv 0.21.0 • openai 1.0.0

from dotenv import dotenv_values
from openai import OpenAI

# load API key from .env
config = dotenv_values(".env")
api_key = config.get("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("Missing OPENAI_API_KEY in .env")

client = OpenAI(api_key=api_key)

def generate_blog(topic: str) -> str:
    """
    Generate a single-paragraph blog blurb about `topic`.
    """
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system",
             "content": "You are a helpful writing assistant. Write one vivid, informative paragraph on the given topic."},
            {"role": "user",
             "content": f"Topic: {topic}\nPlease write one paragraph."}
        ],
        max_tokens=400,
        temperature=0.3,
    )
    return resp.choices[0].message.content.strip()

if __name__ == "__main__":
    topic = "Miami"
    print(generate_blog(topic))
.env
.venv/
__pycache__/
