# Copyright (c) 2026 Phil Hunt

from ...functools.cache import TransitoryCache
from typing import TYPE_CHECKING, Generator
from funcy.flow import collecting
from .torrent import Torrent
from logger2 import Log
from ..url import URL

if TYPE_CHECKING:
    from ..driver import Driver

__all__ = [
    "url",
    "driver",
    "cache",
    "search",
    "_search",
]

# @dead-code-ignore
url = URL("https://thepiratebay11.com/search/{}/1/99/200")

# @dead-code-ignore
driver: 'Driver' = None

cache: TransitoryCache[list[Torrent]] = TransitoryCache('__tpb__')

_BAD_LINE_MSG = "TypeError: can't access property \"children\", lines[30].children[3] is undefined"

@Log.on_call
# @dead-code-ignore
def search(*queries:str) -> Generator[Torrent, None, None]:
    """Search thePirateBay for magnets"""

    for q in queries:
        yield from _search(q)
        yield from _search(q.replace('.', '').replace("'", ''))
        yield from _search(q.replace('.', ' ').replace("'", ' '))

@cache.memoize
@collecting
def _search(query:str) -> Generator[Torrent, None, None]:
    """Search thePirateBay for magnets"""
    from ...time import from_string
    from .name import NameParser
    from .torrent import Torrent
    from ..driver import Driver
    from ...db import Size

    global driver, url

    if driver is None:
        driver = Driver()

    driver.open( url.format(query) )

    # Set driver var 'lines' to a list of lines
    try:
        driver.run("window.lines = document.getElementById('searchResult').children[1].children", False)
    except RuntimeError:
        return

    # Iter from 0 to # of lines
    for x in range(driver.run('return lines.length')):

        _run = lambda c: driver.run(f'return lines[{x}].children{c}', False)

        try:

            t = Torrent()

            t.url = _run("[3].children[0].children[0].href")
            t.size = Size.to_bytes(_run("[4].textContent"))
            t.name = _run("[1].textContent")
            t.seeders = int(_run("[5].textContent"))
            t.leechers = int(_run("[6].textContent"))

            try:
                t.uploaded = from_string(_run("[2].textContent"))
            except TypeError:
                pass
            
            _type = _run("[0].textContent").lower()
            if 'movie' in _type:
                t.type = "Movie"
            elif NameParser(t.name).episode:
                t.type = 'Episode'
            elif 'show' in _type:
                t.type = 'Show'

            yield t

        except (KeyError, RuntimeError) as e:
            if _BAD_LINE_MSG not in str(e):
                Log.VERB(exc_info=True)

