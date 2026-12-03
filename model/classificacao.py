from abc import ABC, abstractmethod

class Classificacao(ABC):
    def __init__(self, campeonato):
        if campeonato is None:
            raise ValueError("É necessário informar um campeonato.")

        self._campeonato = campeonato
        self._tabela = {}

    @property
    def campeonato(self):
        return self._campeonato

    @property
    def tabela(self):
        return self._tabela.copy()

    @abstractmethod
    def atualizar_tabela(self):
        pass

    @abstractmethod
    def mostrar_classificacao(self):
        pass