from model.estatistica import Estatisticas

class EstatisticasEquipe(Estatisticas):
    def __init__(self, equipe):
        self._equipe = equipe
        
    @property
    def jogador(self):
        return self._jogador