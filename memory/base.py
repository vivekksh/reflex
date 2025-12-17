from abc import ABC, abstractmethod
from typing import Any, Dict, List


class CognitiveMemory(ABC):

    @abstractmethod
    def record_event(self, event: Dict) -> None:
        pass

    @abstractmethod
    def miscalibration_risk(self) -> float:
        pass

    @abstractmethod
    def summarize(self) -> Dict:
        pass
