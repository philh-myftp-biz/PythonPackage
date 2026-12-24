# Copyright (c) 2026 Phil Hunt

from ..text import hex
import keyring as kr

__all__ = [
    "Ring",
    "Key",
]

# @dead-code-ignore
class Ring:
    """Wrapper for keyring"""
    
    def __init__(self, name:str) -> None:
        self.rname = name
        self.name: str = 'philh.myftp.biz/' + hex.encode(name)

    def Key(self, name:str) -> 'Key':
        """Get Key in Ring by name"""

        return Key(ring=self, name=name)
    
    __getitem__ = Key

class Key[T]:
    """Wrapper for keyring"""
    
    def __init__(self,
        ring: Ring,
        name: str,
    ):
        self.ring = ring
        self.name = name
        self._base_kw = {
            'service_name': ring.name,
            'username': hex.encode(name),
        }

    def save(self, value:T) -> None:
        """Save value to Key"""
        kr.set_password(
            **self._base_kw,
            password = hex.encode(value=value)            
        )
        
    def read(self) -> None | T:
        """Read value from key"""
        rvalue: str | None = kr.get_password(**self._base_kw)
        if rvalue is not None:
            return hex.decode(rvalue) # pyright: ignore[reportReturnType]
        
    @property
    def exists(self):
        return kr.get_password(**self._base_kw) is not None

    def delete(self):
        if self.exists:
            kr.delete_password(**self._base_kw)

    def prompt(self, secure:bool) -> None:
        """Open GUI window asking for value"""
        from ..gui import Window, Widget

        gui = Window()
        gui.title = 'Keyring Prompt'

        page = gui.Page()
        page += Widget.Text(f'Ring: {self.ring.rname}')
        page += Widget.Text(f'Key: {self.name}')
        page += Widget.Input(self.name, key=self, secure=secure)
        page += Widget.Button('Save', gui.close)

        gui.page = page

        gui.run()
