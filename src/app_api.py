import requests

def get_movie_info_by_id(movie_id):
    url=f'http://moviesapi.ir/api/v1/movies/{movie_id}'
    respones=requests.get(url)
    if respones.status_code!=200:
        return 'error'
    else:
        respones=respones.json()
        movie_name=respones['title']
        year=respones['year']
        country=respones['country']
        imdb_rate=respones['imdb_rating']
        poster=respones['poster']

        return (movie_name,year,country,imdb_rate,poster)
