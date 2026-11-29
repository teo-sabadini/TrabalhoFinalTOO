class Jogador:
    def __init__(self, nome, numero, posicao):
        self._nome = nome
        self._numero = numero
        self._posicao = posicao
        
    @property
    def nome(self):
        return self._nome

    @property
    def numero(self):
      return self._numero

    @property
    def posicao(self):
       return self._posicao

    def __str__(self):
       return f"{self.nome} - Camisa {self.numero} - {self.posicao}"