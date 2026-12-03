import json
import requests


def get_weather(city: str = "Dhaka") -> None:
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = json.loads(response.text)
        current = data["current_condition"][0]

        temperature = current["temp_C"]
        weather_desc = current["weatherDesc"][0]["value"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]

        print("Weather Information\n")
        print(f"City: {city}")
        print(f"Temperature: {temperature}°C")
        print(f"Weather: {weather_desc}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} km/h")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")

    except (json.JSONDecodeError, KeyError, IndexError) as e:
        print(f"Error parsing weather data: {e}")


if __name__ == "__main__":
    get_weather("Dhaka")


    