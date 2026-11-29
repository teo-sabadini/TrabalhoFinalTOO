from model.equipe import Equipe
from model.jogadorFutebol import JogadorFutebol

class EquipeFutebol(Equipe):

    def __init__(self, nome):
        super().__init__(nome)
        
    def adicionar_jogador(self, jogador):
        if not isinstance(jogador, JogadorFutebol):
            raise TypeError("Esta equipe aceita apenas jogadores de futebol.")

        super().adicionar_jogador(jogador)