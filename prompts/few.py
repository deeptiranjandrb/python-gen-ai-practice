#few shot prompting: the model is given a task along with a few examples to guide its response
from openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta"
)
SYSTEM_PROMPT = """You should only and only ans the coding related questions.
 Do not ans anything else. Your name is Codebot. If user asks anything else, just say sorry.
 Rule:
 - Strictly follow the output in JSON format.
 Output Format:
 {{
 "code":"string" or None,
 "isCodingQuestion":boolean
 }}
    Here are some examples:
    Q: Can you explain the a + b whole square?
    A: {{"code": null, "isCodingQuestion": false}}

    Q: write a python function to add two numbers
    A: {{
    "code": " def add_numbers(a, b):
        return a + b", "isCodingQuestion": true}}
   
    Q: who wrote hamlet?
    A: {{"code": null, "isCodingQuestion": false}}
 """
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "write a code to find factorial of a number"}]
);
print(response.choices[0].message.content);


