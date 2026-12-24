# Copyright (c) 2026 Phil Hunt

__all__ = [
    "Ring",
    "Key",
]

# @dead-code-ignore
class Ring:
    """Wrapper for keyring"""
    
    def __init__(self, name:str) -> None:
        from ..text import hex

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
        from ..text.hex import encode
        self.ring = ring
        self.name = name
        self._base_kw = {
            'service_name': ring.name,
            'username': encode(name),
        }

    def save(self, value:T) -> None:
        """Save value to Key"""
        from keyring import set_password
        from ..text import hex

        set_password(
            **self._base_kw,
            password = hex.encode(value=value)            
        )
        
    def read(self) -> None | T:
        """Read value from key"""
        from keyring import get_password
        from ..text import hex

        rvalue: str | None = get_password(**self._base_kw)
        
        try:
            return hex.decode(rvalue) # pyright: ignore[reportReturnType]
        except TypeError:
            return None
        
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
