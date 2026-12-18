import requests

url="https://api.frankfurter.dev/v2/rates?quotes=usd,INR"

response=requests.get(url)

#print(response.json())

data=response.json()
print(data[0]['rate'])
print(data[1]['rate'])