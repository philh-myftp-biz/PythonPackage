# Copyright (c) 2026 Phil Hunt

from typing import Callable

__all__ = [
    "SharedBuffer",
]

class SharedBuffer:

    stop_when: Callable[[], bool] = lambda: False
    """
    Is called before each iteration
    Will stop iteration if returns True 
    """

    def __init__(self) -> None:
        
        self.entries = []
        self.add = self.entries.append

    def __iadd__(self, entry):
        self.entries.append(entry)
        return self

    def __iter__(self):
        return self

    def __next__(self):

        if self.stop_when():

            raise StopIteration()
        
        else:

            while len(self.entries) == 0:
                pass

            entry = self.entries[0]

            del self.entries[0]

            return entry
