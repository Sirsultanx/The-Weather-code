import requests
import json

def get_weather(city_name):
    url = f"https://wttr.in/{city_name}?format=j1"
    
    print(f"\nFetching weather for: {city_name}...")
    
    try:
        response = requests.get(url)
        response.raise_for_status() 
        
        weather_data = response.json()
        
        current_condition = weather_data['current_condition'][0]
        area = weather_data['nearest_area'][0]['areaName'][0]['value']
        country = weather_data['nearest_area'][0]['country'][0]['value']
        
        description = current_condition['weatherDesc'][0]['value']
        temp_c = current_condition['temp_C']
        temp_f = current_condition['temp_F']
        feels_like_c = current_condition['FeelsLikeC']
        feels_like_f = current_condition['FeelsLikeF']
        humidity = current_condition['humidity']
        wind_speed_kmph = current_condition['windspeedKmph']
        wind_speed_mph = current_condition['windspeedMiles']

        print("\n" + "="*30)
        print(f"  Current Weather in: {area}, {country}")
        print("="*30)
        print(f"  Condition: {description}")
        print(f"  Temperature: {temp_c}°C / {temp_f}°F")
        print(f"  Feels Like: {feels_like_c}°C / {feels_like_f}°F")
        print(f"  Humidity: {humidity}%")
        print(f"  Wind Speed: {wind_speed_kmph} km/h / {wind_speed_mph} mph")
        print("="*30 + "\n")

    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            print(f"[Error] Could not find a city named '{city_name}'")
        else:
            print(f"[Error] HTTP error occurred: {err}")
    except requests.exceptions.RequestException as e:
        print(f"[Error] Network connection problem: {e}")
    except Exception as e:
        print(f"[Error] An unexpected error occurred: {e}")

if __name__ == "__main__":
    try:
        city = input("Enter city name (e.g., Riyadh or London): ")
        if city:
            get_weather(city)
        else:
            print("No city name entered.")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")