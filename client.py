import requests

response = requests.get("http://sum-service:5000/sum?a=7&b=3")
print("Response from microservice:", response.json())