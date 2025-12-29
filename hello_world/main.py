from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are an expert in mental health. Only provide advice related to mental health."},
        {"role": "user", "content": "Hello, world!how are you?"}]
);
print(response.choices[0].message.content);