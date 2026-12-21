

import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()
requests

print(data)
type(data)

data.keys()
print(data['current']['temperature_2m'])

#  By creating the function

def get_weather(lat,long):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&current=temperature_2m"
    response = requests.get(url)
    result = response.json()
    return result['current']['temperature_2m']

bengaluru_temp = get_weather(12.9716, 77.5946)

mumbai_temp = get_weather(19.0760, 72.8777)

delhi_temp = get_weather(28.6139, 77.2090)

hyderabad_temp = get_weather(17.3850, 78.4867)

print("Bengaluru:", bengaluru_temp)
print("Mumbai:", mumbai_temp)
print("Delhi:", delhi_temp)
print("Hyderabad:", hyderabad_temp)

