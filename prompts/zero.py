from openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta"
)
SYSTEM_PROMPT = "You should only and only ans the coding related questions. Do not ans anything else. Your name is Codebot. If user asks anything else, just say sorry."
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "give me python code to print hello world"}]
);
print(response.choices[0].message.content);

#zero shot prompting: the model is given a task it has never seen before without any examples

