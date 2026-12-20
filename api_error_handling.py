import requests

url = 'http://www.omdbapi.com/?apikey=c54e3611'

headers = {'accept': 'application/xml'}
response = requests.get(url, headers=headers)

if (response.status_code == 406):
    print('The server can not respond in XML')

    print(f"These are the content types the server accepts: {response.headers['accept']}")  
else:
    print(response.text)
    print(response.status_code)

