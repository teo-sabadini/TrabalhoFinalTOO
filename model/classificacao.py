class Classificacao:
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

    def atualizar_tabela(self):
        raise NotImplementedError("Método deve ser implementado pela subclasse.")

    def mostrar_classificacao(self):
        raise NotImplementedError("Método deve ser implementado pela subclasse.")