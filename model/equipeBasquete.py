from model.equipe import Equipe
from model.jogadorBasquete import JogadorBasquete

class EquipeBasquete(Equipe):

    def __init__(self, nome):
        super().__init__(nome)
        
    def adicionar_jogador(self, jogador):
        if not isinstance(jogador, JogadorBasquete):
            raise TypeError("Esta equipe aceita apenas jogadores de basquete.")

        super().adicionar_jogador(jogador)