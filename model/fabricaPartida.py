from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete

class FabricaPartida:

    @staticmethod
    def criar_partida(modalidade, equipe1, equipe2):

        if modalidade == "Futebol":
            return PartidaFutebol(equipe1, equipe2)

        elif modalidade == "Basquete":
            return PartidaBasquete(equipe1, equipe2)

        else:
            raise ValueError("Modalidade não suportada.")
