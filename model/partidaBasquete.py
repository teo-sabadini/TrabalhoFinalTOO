from model.partida import Partida

class PartidaBasquete(Partida):
    def registrar_resultado(self, placar1, placar2):
        if not isinstance(placar1, int) or isinstance(placar1, bool):
            raise TypeError("O placar precisa ser um número inteiro.")

        if not isinstance(placar2, int) or isinstance(placar2, bool):
            raise TypeError("O placar precisa ser um número inteiro.")

        if placar1 == placar2:
            raise ValueError("Uma partida de basquete não pode terminar empatada.")

        super().registrar_resultado(placar1, placar2)