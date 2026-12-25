# Copyright (c) 2026 Phil Hunt

from .torrent.models import MovieData, ShowData, EpisodeData
from typing import Literal
from .url import URL

__all__ = [
    "_tmdb_key",
    "_tmdb_url",
    "_get_tmdb",
    "_omdb_key",
    "_omdb_url",
    "_get_omdb",
    "movie",
    "_first_season",
    "show",
]

#=================================================================
# TMDB (The Movie Database)

_tmdb_key = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJjYjg3MDhlNGRhZDkxOTI5N2Y2YWExZmNjN2NkYjMzYyIsIm5iZiI6MTc4MzUxOTM2Mi41MTgwMDAxLCJzdWIiOiI2YTRlNTg4MmNjNDg5MDY0MjJmOTBhOGIiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.mZvPMjqmMyNlBoY-wJsWQMruep92MwJqIJ35M65gMSI"

_tmdb_url = URL(
    url = "https://api.themoviedb.org/3/",
    max_age = 10800, # 3 hours
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {_tmdb_key}"
    }
)

def _get_tmdb(path:str, **params) -> dict:
    try:
        return _tmdb_url.child(path, params=params).json # pyright: ignore[reportReturnType]
    except (TimeoutError, ConnectionError):
        return {}

#=================================================================
# OMDB (Open Movie Database)

_omdb_key: Literal['dc888719','2e0c4a98'] = 'dc888719'

_omdb_url = URL(
    url = 'https://www.omdbapi.com/',
    max_age = 10800 # 3 hours
)

def _get_omdb(**params) -> dict:

    data = _omdb_url.copy(
        params = {**params, 'apikey':_omdb_key}
    ).json

    error = data.get('Error')

    if error is None:
        return data # pyright: ignore[reportReturnType]
    elif 'not found!' in error:
        raise IndexError(error)
    else:
        raise ConnectionAbortedError(error)

#=================================================================
# Movie

# @dead-code-ignore
def movie(title:str, year:int) -> None | MovieData:
    """Get details of a movie"""
    from ..time import from_string

    r = _get_omdb(t=title, y=year)

    if bool(r['Response']) and (r['Type'] == 'movie'):
        
        m = MovieData(
            Title = r['Title'],
            imdb_id = r['imdbID'],
        )

        try:
            m.Released = from_string(r['Released'])
        except TypeError:
            pass

        return m

#=================================================================
# Show

_first_season = 0

# @dead-code-ignore
def show(
    title: str,
    year: int
) -> None | ShowData:
    """Get details of a show"""
    from ..time import from_string, from_ymdhms
    
    # Request raw list of seasons
    r1 = _get_omdb(t=title, y=year)

    # Create new 'Show' obj
    show = ShowData(
        Seasons = {},
        Title = title,
        imdb_id = r1['imdbID'],
    )
    
    try:
        show.Released = from_ymdhms(year=year)
    except TypeError:
        pass

    try:
        total_seasons = range(_first_season, int(r1['totalSeasons']))
    except ValueError:
        total_seasons = []
    
    # Iter through all seasons by #
    for s in total_seasons:

        r2: dict = _get_tmdb(f'/tv/{show.tmdb_id}/season/{s}')

        if r2.get('episodes') is None:
            continue

        show.Seasons [f'{s:02d}'] = {}

        # Iterate through the episodes in the season
        for e in r2['episodes']:

            episode = EpisodeData(
                Title = e['name'],
                Number = e['episode_number']
            )
            
            try:
                episode.Released = from_string(e['air_date'])
            except TypeError:
                pass

            show.Seasons [f'{s:02d}'] [f'{episode.Number:02}'] = episode

    return show

#=================================================================
