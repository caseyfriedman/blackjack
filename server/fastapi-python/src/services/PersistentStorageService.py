from abc import ABC, abstractmethod


class PersistentStorageService(ABC):

    @abstractmethod
    def save(key:str, value:str):
        ...



    @abstractmethod
    def get(key: str) -> str:
        ...