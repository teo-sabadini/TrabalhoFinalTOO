from model.partida import Partida

class PartidaBasquete(Partida):

    def registrar_resultado(self, placar1, placar2):
        if placar1 == placar2:
            raise ValueError("Uma partida de basquete não pode terminar empatada.")

        super().registrar_resultado(placar1, placar2)