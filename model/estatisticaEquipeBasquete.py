from model.estatisticaEquipe import EstatisticasEquipe

class EstatisticasEquipeBasquete(EstatisticasEquipe):
    def __init__(self, equipe, pontos=0, rebotes=0, faltas=0, toco_roubo=0):
        super().__init__(equipe)

        self._pontos = pontos
        self._rebotes = rebotes
        self._faltas = faltas
        self._toco_roubo = toco_roubo

    @property
    def pontos_pontos(self):
        return self._pontos

    @property
    def rebotes(self):
        return self._rebotes

    @property
    def faltas(self):
        return self._faltas

    @property
    def toco_roubo(self):
        return self._toco_roubo

    def mostrar_estatisticas(self):
        return (
            f"Equipe: {self._equipe.nome}\n"
            f"Pontos: {self.pontos_pontos}\n"
            f"Rebotes: {self.rebotes}\n"
            f"Faltas: {self.faltas}\n"
            f"Tocos e roubos de bola: {self.toco_roubo}\n"
        )