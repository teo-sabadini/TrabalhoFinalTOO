class Jogador:
    def __init__(self, nome, numero, posicao):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do jogador não pode ser vazio.")

        if not isinstance(numero, int) or isinstance(numero, bool):
            raise TypeError("O número da camisa precisa ser inteiro.")

        if numero < 1:
            raise ValueError("O número da camisa precisa ser positivo.")

        if not isinstance(posicao, str) or not posicao.strip():
            raise ValueError("A posição do jogador não pode ser vazia.")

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
