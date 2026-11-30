from model.estatisticaJogador import EstatisticasJogador

class EstatisticasJogadorFutebol(EstatisticasJogador):
    def __init__(self, jogador, gols=0, assistencias=0, faltas=0, defesas=0, cartoesV=0, cartoesA=0, finalizacao=0):
        super().__init__(jogador)
        
        self._gols = gols
        self._assistencias = assistencias
        self._faltas = faltas
        self._defesas = defesas
        self._cartoesV = cartoesV
        self._cartoesA = cartoesA
        self.finalizacao = finalizacao
        
    @property
    def gols(self):
        return self._gols

    @property
    def assistencias(self):
        return self._assistencias

    @property
    def faltas(self):
        return self._faltas
    
    @property
    def defesas(self):
        return self._defesas

    @property
    def cartoesV(self):
        return self._cartoesV

    @property
    def cartoesA(self):
        return self._cartoesA
    
    @property
    def finalizacoes(self):
        return self._finalizacoes
        
    def mostrar_estatisticas(self):
        return (
            f"Jogador: {self._jogador.nome}\n"
            f"Gols: {self.gols}\n"
            f"Assistências: {self.assistencias}\n"
            f"Faltas: {self.faltas}"
            f"Defesas: {self.defesas}\n"
            f"Cartões Amarelos: {self.cartoesA}\n"   
            f"Cartões Vermelhos: {self.cartoesV}\n"   
            f"Finalizações: {self.finalizações}\n"
        )