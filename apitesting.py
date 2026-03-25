import requests
response = requests.get('https://optcgapi.com/api/sets/card/OP12-040')
response_text = response.json()
print(response_text)