import requests

url = 'http://www.omdbapi.com/?t=stranthings&apikey=c54e3611'

headers = {'accept': 'application/xml'}
response = requests.get(url, headers=headers)

print(response.json())

if (response.status_code == requests.codes.OK):
    print('The server responded successfully!')
elif (response.status_code == requests.codes.not_found):
    print('Oops, that API could not be found!')

print(response.status_code)
