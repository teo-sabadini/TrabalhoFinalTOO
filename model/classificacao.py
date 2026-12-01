class Classificacao:
    def __init__(self, campeonato):
        self._campeonato = campeonato
        self._tabela = {}

    @property
    def campeonato(self):
        return self._campeonato

    @property
    def tabela(self):
        return self._tabela.copy()

    def atualizar_tabela(self):
        pass

    def exibir_classificacao(self):
        pass