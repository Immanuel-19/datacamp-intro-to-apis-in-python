import requests, time

longestMovieLength = 0
longestMovieTitle = ""
page_number = 1

while True:
    params = {'page': page_number, 'per_page': 500}
    response = requests.get('http://www.omdbapi.com/?apikey=c54e3611', params=params)
    response.raise_for_status()
    response_data = response.json()
    
    print(f'Fetching movies page {page_number}')

    if len(response_data['Response']) == 0:
        break

    for movie in response_data['Response']:
        if(movie['Runtime'] > longestMovieLength):
            longestMovieLength = movie['Runtime']
            longestMovieTitle = movie['Title']

    page_number = page_number + 1
    
    # Add your fix here
    # time.sleep(3)

print('The longest movie in my movie library is: ' + longestMovieTitle)