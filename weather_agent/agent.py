# Chain of thought Prompting
from openai import OpenAI
from dotenv import load_dotenv
import json
load_dotenv()
# client = OpenAI(
#     api_key="",
#     base_url="https://generativelanguage.googleapis.com/v1beta"
# )
def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=3"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is: {response.text}"
    else:
        return "Sorry, I couldn't fetch the weather information right now."
client = OpenAI()
SYSTEM_PROMPT = """
    You're an expert AI assistant in resolving user queries using chain of thought. 
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. the PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give OUTPUT.
    You can also call a tool if required from the list of available tools.
    Rules: 
    - Strictly follow the given JSON output format.
    - Only run one step at a time.
    - The sequence of steps is START( where user gives an input), PLAN(That can be 
    multiple times) and finally OUPUT(which is going to be displayed to the user).

    Output JSON format:
    {"step": "START" or "PLAN" or "OUTPUT" or "FUNCTION",
    "content: "string describing the step"}
    Available Tools:
    1. get_weather(city: str) -> str : Fetches the current weather information for the specified city.
    Example 1:
    START: Hey, can you solve 2 + 3 * 5 / 10
    PLAN: {"step": "PLAN", "content": "Seems like users is interesting in math problem"}
    PLAN: {"step": "PLAN", "content": "As per BODMAS, first I need to do multiplication and division"}
    PLAN: {"step": "PLAN", "content": "So, 3 * 5 = 15"}
    PLAN: {"step": "PLAN", "content": "Now, 15 / 10 = 1.5"}
    PLAN: {"step": "PLAN", "content": "Now, I need to do addition"}
    PLAN: {"step": "PLAN", "content": "So, 2 + 1.5 = 3.5"}
    OUTPUT: {"step": "OUTPUT", "content": "The final answer is 3.5"}

    Example 2:
    START: What's the weather like in New York today?
    PLAN: {"step": "PLAN", "content": "User is asking for current weather in     New York"}
    FUNCTION: {"step": "FUNCTION", "content": "get_weather('New York')"}
    OUTPUT: {"step": "OUTPUT", "content": "The weather in New York is: New York: 🌦️ +22°C"}
"""
message_history = [
        {"role": "system", "content": SYSTEM_PROMPT},
]
print("\n\n\n")
user_query = input("Query: ")
message_history.append({"role": "user", "content": user_query})
while True:
    response = client.chat.completions.create(
        model="gpt-4-turbo",
        response_format={
            "type": "json_object"},
        messages=message_history
    )
    raw_result = response.choices[0].message.content
    parsed_result = json.loads(raw_result)
    # print(f"AI Response: {parsed_result}")
    message_history.append({"role": "assistant", "content": raw_result})
    if parsed_result['step'] == 'START':
        print("Thinking...", parsed_result['content'])
        continue
    if parsed_result['step'] == 'PLAN':
        print("Planning...", parsed_result['content'])
        continue
    if parsed_result['step'] == 'OUTPUT':
        print("Final Output:", parsed_result['content'])
        break
print("\n\n\n")
