from model.partidaFutebol import PartidaFutebol
from model.classificacao import Classificacao


class ClassificacaoMataMata(Classificacao):
    def __init__(self, campeonato):
        super().__init__(campeonato)

        self._confrontos = []
        self._classificados = []
        self._eliminados = []
        self._campeao = None
        self._fase_atual = 0

    @property
    def confrontos(self):
        return self._confrontos.copy()

    @property
    def classificados(self):
        return self._classificados.copy()

    @property
    def eliminados(self):
        return self._eliminados.copy()

    @property
    def campeao(self):
        return self._campeao

    def iniciar_mata_mata(self):
        if self.campeonato.status == "Campeonato não iniciado":
            raise ValueError("O campeonato precisa ser iniciado.")

        equipes = self.campeonato.equipes.copy()

        if len(equipes) < 2:
            raise ValueError("São necessárias pelo menos duas equipes.")

        self._confrontos = []
        self._classificados = []
        self._eliminados = []
        self._campeao = None
        self._fase_atual = 1

        quantidade_equipes = len(equipes)
        quantidade_confrontos = quantidade_equipes // 2

        avancos_automaticos = []

        if quantidade_equipes % 2 != 0:
            avancos_automaticos.append(equipes.pop())

        confrontos = []

        for i in range(quantidade_confrontos):
            equipe1 = equipes.pop(0)
            equipe2 = equipes.pop(0)

            confrontos.append({
                "equipe1": equipe1,
                "equipe2": equipe2,
                "vencedor": None
            })

        self._confrontos.append(confrontos)
        self._classificados = avancos_automaticos.copy()

    def registrar_vencedor(self, equipe):
        if self._fase_atual == 0:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        confrontos = self._confrontos[self._fase_atual - 1]

        for confronto in confrontos:
            if confronto["vencedor"] is not None:
                if equipe == confronto["equipe1"] or equipe == confronto["equipe2"]:
                    raise ValueError("Este confronto já possui vencedor.")

            if equipe == confronto["equipe1"] or equipe == confronto["equipe2"]:
                if equipe not in [confronto["equipe1"], confronto["equipe2"]]:
                    raise ValueError("Equipe não participa deste confronto.")

                confronto["vencedor"] = equipe

                if equipe == confronto["equipe1"]:
                    self._eliminados.append(confronto["equipe2"])
                else:
                    self._eliminados.append(confronto["equipe1"])

                self._classificados.append(equipe)
                return

        raise ValueError("Equipe não encontrada nos confrontos atuais.")

    def avancar_fase(self):
        if self._fase_atual == 0:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        confrontos = self._confrontos[self._fase_atual - 1]

        for confronto in confrontos:
            if confronto["vencedor"] is None:
                raise ValueError("Ainda existem confrontos sem vencedor.")

        equipes = self._classificados.copy()

        if len(equipes) == 1:
            self._campeao = equipes[0]
            return

        self._classificados = []
        novos_confrontos = []

        for i in range(0, len(equipes) - 1, 2):
            novos_confrontos.append({
                "equipe1": equipes[i],
                "equipe2": equipes[i + 1],
                "vencedor": None
            })

        if len(equipes) % 2 != 0:
            self._classificados.append(equipes[-1])

        self._confrontos.append(novos_confrontos)
        self._fase_atual += 1
