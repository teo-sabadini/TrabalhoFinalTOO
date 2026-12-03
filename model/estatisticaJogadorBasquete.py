from model.estatisticaJogador import EstatisticasJogador

class EstatisticasJogadorBasquete(EstatisticasJogador):
    def __init__(self, jogador, pontos=0, rebotes=0, assistencias=0, roubos=0, tocos=0, perdas=0, faltas=0):
        super().__init__(jogador)
        
        self._pontos = pontos
        self._rebotes = rebotes
        self._assistencias = assistencias
        self._roubos = roubos
        self._tocos = tocos
        self._perdas = perdas
        self._faltas = faltas
        
    @property
    def pontos(self):
        return self._pontos

    @property
    def rebotes(self):
        return self._rebotes

    @property
    def assistencias(self):
        return self._assistencias

    @property
    def roubos(self):
        return self._roubos

    @property
    def tocos(self):
        return self._tocos
    
    @property
    def perdas(self):
        return self._perdas
        
    @property
    def faltas(self):
        return self._faltas
    
    def mostrar_estatisticas(self):
        return (
            f"Jogador: {self._jogador.nome}\n"
            f"Pontos: {self.pontos}\n"
            f"Rebotes: {self.rebotes}\n"
            f"Assistências: {self.assistencias}\n"
            f"Roubos de bola: {self.roubos}\n"
            f"Tocos: {self.tocos}\n"
            f"Perdas de bola: {self.perdas}\n"
            f"Faltas: {self.faltas}\n"
            )