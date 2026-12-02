from model.jogador import Jogador

class JogadorBasquete(Jogador):
    def __init__(self, nome, numero, posicao, altura, peso):
        super().__init__(nome, numero, posicao)

        if isinstance(altura, bool) or not isinstance(altura, (int, float)):
            raise TypeError("A altura precisa ser numérica.")

        if altura <= 0:
            raise ValueError("A altura precisa ser positiva.")

        if isinstance(peso, bool) or not isinstance(peso, (int, float)):
            raise TypeError("O peso precisa ser numérico.")

        if peso <= 0:
            raise ValueError("O peso precisa ser positivo.")

        self._altura = altura
        self._peso = peso

    @property
    def altura(self):
        return self._altura

    @property
    def peso(self):
        return self._peso

    def __str__(self):
        return f"{self.nome} - Camisa {self.numero} - {self.posicao} - {self.altura} m - {self.peso} kg"
