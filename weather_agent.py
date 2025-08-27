import os #os: Operating system ke environment variables ko access karne ke liye.
import requests #Web APIs se data lene ke liye (HTTP requests).
import google.generativeai as genai #Gemini (Google ka AI model) ke functions use karne ke liye.
from dotenv import load_dotenv #.env file se secret keys load karne ke liye.

#load keys from .env file
load_dotenv() #.env file se environment variable ko load kre ga
#genai: .env file se GEMINI_API_KEY ki value read karta hai.
#"Configure" ka matlab hai kisi cheez ko use karne se pehle uski settings ya zaroori maloomat dena taake woh sahi tareeke se kaam kare.
# to yaha m gemini ko smjha ri hu k ye meri api key h ab mjhe mje ab services ko use kerne do

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
#weather tool function
def get_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}" #q={city} city ko query m bheja hai
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        temp_c = data['current']['temp_c']
        condition = data['current']['condition']['text']
        return f"The temperature in {city} is {temp_c}°C with {condition}."
    #current: weather ka current section uthaya
    #condition: weather condition uthaya
    #Text: condtion ka text i.e rainy,sunny etc.
    #temp_c: temperature ko celsius m convert kiya

    else:
        return f"Sorry, I couldn't retrieve the weather for {city}."
    #Define weather tool
weather_tool = {
    "name": "get_weather",
    "function": get_weather,
    "description": "Gets current weather for a given city."
}
if __name__ == "__main__":
    city_name = "Karachi"
    result = get_weather(city_name)
    print(result)