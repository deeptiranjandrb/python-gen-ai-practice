from openai import OpenAI
from dotenv import load_dotenv
import requests
load_dotenv()
client = OpenAI()
def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=3"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is: {response.text}"
    else:
        return "Sorry, I couldn't fetch the weather information right now."
def main():
    user_query = input("👤 ")
    response = client.chat.completions.create(
        model="gpt-4-turbo",
        messages=[
            # {"role": "system", "content": "You are a weather agent. Provide accurate and concise weather information based on user queries."},
            {"role": "user", "content": user_query}
        ]
    )
    print(f"🤖: {response.choices[0].message.content}")

# main()
print(get_weather("New York"))