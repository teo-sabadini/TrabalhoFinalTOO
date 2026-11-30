from abc import ABC, abstractmethod

class Estatisticas(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def mostrar_estatisticas(self):
        pass