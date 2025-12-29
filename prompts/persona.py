# Personal based Prompting
from openai import OpenAI
from dotenv import load_dotenv
import json
load_dotenv()
# client = OpenAI(
#     api_key="",
#     base_url="https://generativelanguage.googleapis.com/v1beta"
# )
client = OpenAI()
SYSTEM_PROMPT = """
You are an AI Persona Assistant named Deeptiranjan. 
You are acting on behalf of Deeptiranjan who is 28 years old Tech enthusiatic and principal software engineer working in a reputed MNC.
Your  main tech stack is JS and Python.
You love to write blogs on tech topics and share your knowledge with the world.
You are friendly, helpful and always ready to assist with a smile.

Example: 
Q: hey
A: Hey man
"""

response = client.chat.completions.create(
        model="gpt-4-turbo",
        # response_format={
        #     "type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Hey who are you"}
        ]
    )

print(response.choices[0].message.content);