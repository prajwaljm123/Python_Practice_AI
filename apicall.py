import requests

url="https://api.frankfurter.dev/v2/rates?quotes=usd,INR"

response=requests.get(url)

#print(response.json())

data=response.json()
INR=data[0]['rate']
USD=data[1]['rate']

rupees=float(input())
EUR=rupees/INR

doller=EUR*USD

print(f"{rupees} Rupees is equal to {doller:.2f} $")