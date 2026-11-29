from model.jogador import Jogador

class JogadorBasquete(Jogador):

    def __init__(self, nome, numero, posicao, altura, peso):
        super().__init__(nome, numero, posicao)
        self._altura = altura
        self._peso = peso

    @property
    def altura(self):
        return self._altura

    @property
    def peso(self):
        return self._peso
    
    def __str__(self):
        return f"{self.nome} - Camisa {self.numero} - {self.posicao} - {self.altura} - {self.peso}"