import requests
from datetime import datetime

API_KEY = "477673b6caef1a8ed5173848a9b1a4e3"

print("=" * 60)
print("           Weather Information Application")
print("=" * 60)

print("\nThis application provides real-time weather information.")
print("You can enter any city name to get current weather details.\n")

city = input("Enter City Name: ").strip()

url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={city}&appid={API_KEY}&units=metric"
)

try:
    response = requests.get(url)
    # print(response.status_code)
    # print(response.text)
    data = response.json()
    if data.get("cod") != 200:
        print("\nCity not found.")
        print("Please enter the official city name.")
        print("Example: Visakhapatnam instead of Vizag.")
    if data.get("cod") != 200:
        print("\nAPI Response:")
        print(data)

    else:
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["description"].title()
        wind_speed = data["wind"]["speed"]

        print("\n" + "=" * 60)
        print(f"Date & Time      : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        print("                    WEATHER REPORT")
        print("=" * 60)

        print(f"City               : {city_name}")
        print(f"Country            : {country}")
        print(f"Temperature        : {temperature} °C")
        print(f"Feels Like         : {feels_like} °C")
        print(f"Humidity           : {humidity}%")
        print(f"Pressure           : {pressure} hPa")
        print(f"Weather Condition  : {weather}")
        print(f"Wind Speed         : {wind_speed} m/s")

        print("\nWeather Advice:")

        if temperature > 35:
            print("- Very hot weather. Stay hydrated.")
        elif temperature > 25:
            print("- Warm weather. Light clothing is recommended.")
        elif temperature > 15:
            print("- Pleasant weather conditions.")
        else:
            print("- Cool weather. Consider carrying a jacket.")

        print("=" * 60)

except requests.exceptions.RequestException:
    print("\nNetwork error. Please check your internet connection.")

except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")