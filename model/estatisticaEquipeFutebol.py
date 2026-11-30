from model.estatisticaEquipe import EstatisticasEquipe

class EstatisticasEquipeFutebol(EstatisticasEquipe):
    def __init__(self, equipe, gols=0, posse=0, finalizacoes=0, faltas=0, cartoesA=0, cartoesV=0):
        super().__init__(equipe)

        self._gols = gols
        self._posse = posse
        self._finalizacoes = finalizacoes
        self._faltas = faltas
        self._cartoesA = cartoesA
        self._cartoesV = cartoesV

    @property
    def gols(self):
        return self._gols

    @property
    def posse(self):
        return self._posse

    @property
    def finalizacoes(self):
        return self._finalizacoes

    @property
    def faltas(self):
        return self._faltas

    @property
    def cartoesA(self):
        return self._cartoesA

    @property
    def cartoesV(self):
        return self._cartoesV

    def mostrar_estatisticas(self):
        return (
            f"Equipe: {self._equipe.nome}\n"
            f"Gols: {self.gols}\n"
            f"Posse de bola: {self.posse}%\n"
            f"Finalizações: {self.finalizacoes}\n"
            f"Faltas: {self.faltas}\n"
            f"Cartões amarelos: {self.cartoesA}\n"
            f"Cartões vermelhos: {self.cartoesV}\n"
        )