from abc import ABC, abstractmethod

class BaseSkill(ABC):
    name: str
    description: str

    @abstractmethod
    def execute(self, message: str) -> str:
        pass
