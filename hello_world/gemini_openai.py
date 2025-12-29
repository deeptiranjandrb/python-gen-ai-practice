from openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta"
)
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": "You are an expert in mental health. Only provide advice related to mental health."},
        {"role": "user", "content": "Hello, world!how are you?"}]
);
print(response.choices[0].message.content);