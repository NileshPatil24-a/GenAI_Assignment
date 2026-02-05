import requests
import os

def get_weather(city: str):
    """
    Fetches real-time weather data for a specific city.
    Requires an OPENWEATHER_API_KEY in the .env file.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return "Error: Weather API Key is missing."

    # Units=metric provides Celsius
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        # OpenWeatherMap returns a 'cod' field to indicate status
        if data.get("cod") != 200:
            return f"Error: {data.get('message', 'City not found')}"

        main = data["main"]
        weather = data["weather"][0]
        
        return {
            "city": data["name"],
            "temperature": f"{main['temp']}°C",
            "feels_like": f"{main['feels_like']}°C",
            "condition": weather["description"],
            "humidity": f"{main['humidity']}%"
        }
    except Exception as e:
        return f"Weather Tool Error: {str(e)}"