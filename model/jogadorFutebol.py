from model.jogador import Jogador

class JogadorFutebol(Jogador):
    def __init__(self, nome, numero, posicao, peDominante, peso):
        super().__init__(nome, numero, posicao)

        if not isinstance(peDominante, str):
            raise TypeError("O pé dominante precisa ser um texto.")

        if peDominante not in ["Direito", "Esquerdo", "Ambidestro"]:
            raise ValueError("Pé dominante inválido.")

        if isinstance(peso, bool) or not isinstance(peso, (int, float)):
            raise TypeError("O peso precisa ser numérico.")

        if peso <= 0:
            raise ValueError("O peso precisa ser positivo.")

        self._peDominante = peDominante
        self._peso = peso

    @property
    def peDominante(self):
        return self._peDominante

    @property
    def peso(self):
        return self._peso

    def __str__(self):
        return f"{self.nome} - Camisa {self.numero} - {self.posicao} - {self.peso} kg - {self.peDominante}"
