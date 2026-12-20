import json

album = {'id': 42, 'title': 'Back in Black'}

print(type(album))

string = json.dumps(album)

print(type(string))

album = json.loads(string)

print(type(album))