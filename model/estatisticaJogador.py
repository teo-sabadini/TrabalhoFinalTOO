from model.estatistica import Estatisticas

class EstatisticasJogador(Estatisticas):
    def __init__(self, jogador):
        self._jogador = jogador

    @property
    def jogador(self):
        return self._jogador