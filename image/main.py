from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "https://images.pexels.com/photos/10598842/pexels-photo-10598842.jpeg"}},
            {"type": "text", "text": "create a instrgram post caption for this image with hashtags"}
        ],
    }
    ]
)
print("caption: ", response.choices[0].message.content);