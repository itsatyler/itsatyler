from abc import ABC, abstractmethod
from typing import Protocol
from dataclasses import dataclass
from enum import Enum

class HumorLevel(Enum):
    ELITE: str = "engineer"

@dataclass
class Statement(ABC):
    content: str
    
    @abstractmethod
    def validate(self) -> bool:
        pass

class IJokeFactory(Protocol):
    def create_joke(self, humor_level: HumorLevel) -> 'Joke':
        ...

class Joke(Statement):
    """
    hehe overengineering is fun. If you can spot the over overengineered solution...you get...
    a prize... 
    """
    def __init__(self, content: str, humor_level: HumorLevel = HumorLevel.ELITE):
        super().__init__(content)
        self.humor_level = humor_level
        
    def validate(self) -> bool: # heh...funny me...
        """...you are validated with love...❤️"""
        return len(self.content) > 0

class JokeFactory:
    """Concrete implementation of IJokeFactory because we're SOLID engineers...yeaaaa..."""
    
    def create_joke(self, humor_level: HumorLevel) -> Joke:
        joke_content = {
            HumorLevel.ELITE: "Hello World!",
        }
        return Joke(joke_content[humor_level], humor_level)


factory = JokeFactory()
my_joke = factory.create_joke(HumorLevel.ELITE)
print(my_joke.content)