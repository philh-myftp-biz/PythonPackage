# Copyright (c) 2026 Phil Hunt

from ..process.SubProcess import RunHidden, StartDetached, SubProcess
from ..functools.cache.prop import cached_property_ttl
from ..pc.hardware import Device, HealthStatus as HS
from json.decoder import JSONDecodeError
from functools import cached_property
from ..db.keyring import Ring
from ..pc import Path

__all__ = [
    "ServiceDisabledError",
    "Service",
]

_lock_ring = Ring("philh_myftp_biz/Service/locks")

class ServiceDisabledError(Exception):

    def __init__(self, serv:'Service') -> None:
        super().__init__(serv.Name)

class Service(Device):
    """
    EXAMPLE:
    
    ```
    serv = Service('/service/')
    ```

    './service/*'
        - Running.* (Outputs 'true' or 'false' whether the service is running)
        - Run.*  (Runs the service)
        - Stop.* (Stops the service)
    """

    def __init__(self,
        path: 'str | Path',
        *args: str
    ) -> None:
        from ..array import stringify

        #==============================
        # INIT

        self.path = Path(path)
        Device.__init__(self)

        self.args = stringify(args)

        self._lock = _lock_ring.Key(self.Name)
        self.enable = self._lock.delete

        #==============================

    @cached_property
    def Name(self) -> str:
        return str(self.path)
    
    @property
    def Connected(self) -> bool:
        return self.running

    @property
    def HealthStatus(self) -> HS:
        if not self.exists:
            return HS.MISSING
        elif self.running:
            return HS.RUNNING
        else:
            return HS.STOPPED

    @property
    def exists(self) -> bool:
        return self.path.exists

    def file(self, name:str) -> Path:

        # Iter through all children of the service path
        for p in self.path.children:

            ISFILE = p.is_file
            NAMEEQ = (p.name.lower() == name.lower())
            
            if ISFILE and NAMEEQ:

                return p

        raise FileNotFoundError(f'{self.path}/{name}.*')

    def _run(self,
        name: str,
        runner: type[SubProcess] = RunHidden,
    ) -> tuple[Path, SubProcess]:
        file = self.file(name)
        proc = runner(
            file, 
            *self.args,
            terminal = None,
            dir = self.path,
        )
        return file, proc

    def start(self,
        force: bool = False    
    ) -> tuple[Path|None, SubProcess|None]:
        """Start the Service"""

        if force:
            pass
        elif self.running:
            return None, None
        elif not self.enabled:
            raise ServiceDisabledError(self)

        self.stop()
        
        try:
            return self._run('Start')
        except FileNotFoundError:
            return self._run('Run', StartDetached)

    @cached_property_ttl(ttl=2)
    def running(self) -> bool:
        """Service is running"""

        if self.pymod.exists:
            return True

        try:
            return self._run(name='Running')[1].output(format='json') # pyright: ignore[reportReturnType]
        
        except (JSONDecodeError, AttributeError, FileNotFoundError, PermissionError):
            return False

    @cached_property
    def pymod(self):
        from ..process.pymod import PyModule
        return PyModule(self.path)
    
    def stop(self) -> tuple[Path, SubProcess]:
        """Stop the Service"""
        self.pymod.stop()
        return self._run('Stop')

    @property
    def enabled(self) -> bool:
        return self.exists and not self._lock.exists

    def disable(self,
        stop: bool = True
    ) -> None:
        if self.enabled:
            self._lock.save(1)
            if stop:
                self.stop()

