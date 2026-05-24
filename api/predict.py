import requests

url = "http://127.0.0.1:8080/predict/"

sample = [
    {
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41.0,
        "total_rooms": 880.0,
        "total_bedrooms": 129.0,
        "population": 322.0,
        "households": 126.0,
        "median_income": 8.3252,
        "ocean_proximity": "NEAR BAY",
    }
]

response = requests.post(url, json=sample)
print(response.status_code)
print(response.json())
