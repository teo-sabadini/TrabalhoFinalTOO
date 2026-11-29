class Partida:
    def __init__(self, equipe1, equipe2):
        if equipe1 == equipe2:
            raise ValueError("Uma equipe não pode jogar contra ela mesma.")
        
        self ._equipe1 = equipe1
        self._equipe2 = equipe2
        self._resultado = None
    
    @property
    def equipe1(self):
        return self._equipe1

    @property
    def equipe2(self):
        return self._equipe2

    @property
    def resultado(self):
        return self._resultado
    
    def registrar_resultado(self, placar1, placar2):
        if placar1 < 0 or placar2 < 0:
            raise ValueError("O placar não pode ser negativo.")

        self._resultado = (placar1, placar2)
        
    def vencedor(self):
        if self._resultado is None:
            return None
        
        placar1, placar2 = self._resultado

        if placar1 > placar2:
            return self.equipe1
        
        elif placar2 > placar1:
            return self.equipe2

        return None
    
    def perdedor(self):
        if self._resultado is None:
            return None

        placar1, placar2 = self._resultado

        if placar1 > placar2:
            return self.equipe2
        
        elif placar2 > placar1:
            return self.equipe1

        return None
    
    def __str__(self):
        if self._resultado is None:
            return f"{self.equipe1.nome} x {self.equipe2.nome} - Não realizada"

        placar1, placar2 = self._resultado

        return f"{self.equipe1.nome} {placar1} x {placar2} {self.equipe2.nome}"