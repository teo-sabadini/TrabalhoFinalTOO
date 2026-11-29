from model.jogador import Jogador

class JogadorFutebol(Jogador):

    def __init__(self, nome, numero, posicao, peDominante, peso):
        super().__init__(nome, numero, posicao)
        self._peDominante = peDominante
        self._peso = peso

    @property
    def peDominante(self):
        return self._peDominante

    @property
    def peso(self):
        return self._peso
    
    def __str__(self):
        return f"{self.nome} - Camisa {self.numero} - {self.posicao} - {self.peso} - {self.peDominante}"