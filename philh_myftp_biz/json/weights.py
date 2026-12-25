# Copyright (c) 2026 Phil Hunt

from frozendict import deepfreeze
from typing import Any

__all__ = [
    "Weights",
]

class Weights:
    """```

    class WeightsImpl(Weights):
        def TITLE(self, sample, control):
            return (sample == control)
    
    weights = WeightsImpl(
        TITLE = 'MyTitle'
    )

    weights(
        TITLE = 'MyTitle1'
    ) -> False

    weights(
        TITLE = 'MyTitle'
    ) -> True

    ```"""
    
    def __init__(self, **controls) -> None:
        self.controls = deepfreeze(controls)

    def check(self, key: str, sample: Any) -> tuple[bool, str, str]:

        control = self.controls[key]
        
        valid = getattr(self, key) (
            sample = sample,
            control = control,
        )

        return valid, sample, control

    def __call__(self, **samples) -> bool:
        from logger2 import Log

        logm: str = 'Weighing Samples:'
        valid = True

        for key in self.controls.keys():

            _valid, sample, control = self.check(key, samples[key])

            valid &= _valid

            logm += f'\n{key}={_valid:d} | {sample=} | {control=}'

        logm += f'\n{valid=}'
 
        Log.VERB(logm)

        return valid

