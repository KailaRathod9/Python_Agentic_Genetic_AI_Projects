import requests

city = "Hyderabad"

api_url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name" : city,
}

request = requests.get(api_url,params=params)
print(request.status_code)
print(request.text)

latitude = 17.38405
longitude =78.45636

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude" : latitude,
    "longitude" : longitude,
    "currency" : "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone" :"auto"

}