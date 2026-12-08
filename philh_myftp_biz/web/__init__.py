# Copyright (c) 2026 Phil Hunt

from os import environ

__all__ = [
    "URL",
    "Session",
    "Adapter",
    "RetryStrat",
    "FirewallException",
    "IP",
    "Port"   
]

if not environ.get('STUBGEN'):
    from .url import URL
    from .session import Session, Adapter, RetryStrat

from ._web import FirewallException, IP

# @dead-code-ignore
class Port:
    """Details of a port on a network device"""

    def __init__(self,
        port: int,
        host: str = '127.0.0.1'
    ) -> None:
        
        self.port: int = port

        self.addr: tuple[str, int] = (host, port)

    @property
    def listening(self) -> bool:
        """Check if Port is listening/in use"""
        from quicksocketpy import socket
        from socket import SHUT_RDWR

        sock = socket()

        try:
            
            sock.connect(self.addr)
            sock.shutdown(SHUT_RDWR)
            
            sock.close()

            return True

        except OSError:

            sock.close()
            return False

    def __int__(self) -> int:
        return self.port
    
    def __repr__(self) -> str:
        return f"Port({self.port})"
