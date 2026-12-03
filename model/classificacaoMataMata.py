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

    @property
    def finalizado(self):
        return self._campeao is not None

    def iniciar_mata_mata(self, classificados=None):
        if self._fase_atual != 0:
            raise ValueError("O mata-mata já foi iniciado.")

        if self.campeonato.status != "Campeonato em andamento":
            raise ValueError("O campeonato precisa estar em andamento.")

        confrontos = []
        avancos_automaticos = []

        if isinstance(classificados, list):
            equipes = classificados.copy()

            if len(equipes) < 2:
                raise ValueError("São necessárias pelo menos duas equipes.")

            participantes = []

            for equipe in equipes:
                if equipe not in self.campeonato.equipes:
                    raise ValueError("Equipe não cadastrada no campeonato.")

                if equipe in participantes:
                    raise ValueError("Equipe classificada mais de uma vez.")

                participantes.append(equipe)

            if len(equipes) % 2 != 0:
                avancos_automaticos.append(equipes.pop())

            for i in range(len(equipes) // 2):
                confrontos.append({
                    "equipe1": equipes[i],
                    "equipe2": equipes[len(equipes) - 1 - i],
                    "vencedor": None
                })

        elif classificados is not None:
            if not isinstance(classificados, dict):
                raise TypeError("Os classificados precisam ser uma lista ou um dicionário.")

            if not classificados:
                raise ValueError("Não existem grupos classificados.")

            grupos = []

            for nome_grupo in classificados:
                if nome_grupo not in self.campeonato.grupos:
                    raise ValueError("Grupo não encontrado no campeonato.")

                if not isinstance(classificados[nome_grupo], list):
                    raise TypeError("Os classificados do grupo precisam estar em uma lista.")

                if not classificados[nome_grupo]:
                    raise ValueError("O grupo não possui equipes classificadas.")

                grupos.append(nome_grupo)

            if len(grupos) % 2 != 0:
                raise ValueError("A quantidade de grupos precisa ser par.")

            participantes = []

            for nome_grupo in grupos:
                for equipe in classificados[nome_grupo]:
                    if equipe not in self.campeonato.equipes:
                        raise ValueError("Equipe não cadastrada no campeonato.")

                    if equipe in participantes:
                        raise ValueError("Equipe classificada mais de uma vez.")

                    participantes.append(equipe)

            if len(participantes) < 2:
                raise ValueError("São necessárias pelo menos duas equipes.")

            for i in range(0, len(grupos), 2):
                grupo_a = classificados[grupos[i]]
                grupo_b = classificados[grupos[i + 1]]

                if len(grupo_a) != len(grupo_b):
                    raise ValueError("Os grupos precisam ter a mesma quantidade de classificados.")

                for j in range(len(grupo_a)):
                    confrontos.append({
                        "equipe1": grupo_a[j],
                        "equipe2": grupo_b[len(grupo_b) - 1 - j],
                        "vencedor": None
                    })

        else:
            equipes = self.campeonato.equipes.copy()

            if len(equipes) < 2:
                raise ValueError("São necessárias pelo menos duas equipes.")

            if len(equipes) % 2 != 0:
                avancos_automaticos.append(equipes.pop())

            for i in range(len(equipes) // 2):
                confrontos.append({
                    "equipe1": equipes[i],
                    "equipe2": equipes[len(equipes) - 1 - i],
                    "vencedor": None
                })

        if not confrontos:
            raise ValueError("Não foi possível criar os confrontos.")

        self._confrontos.append(confrontos)
        self._classificados = avancos_automaticos.copy()
        self._fase_atual = 1

    def registrar_vencedor(self, partida):
        if self._fase_atual == 0:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        if self.finalizado:
            raise ValueError("O mata-mata já foi encerrado.")

        if partida is None:
            raise ValueError("A partida precisa ser informada.")

        if partida.resultado is None:
            raise ValueError("A partida ainda não possui resultado.")

        confrontos = self._confrontos[self._fase_atual - 1]

        for confronto in confrontos:
            equipes_correspondem = (
                partida.equipe1 == confronto["equipe1"] and
                partida.equipe2 == confronto["equipe2"]
            ) or (
                partida.equipe1 == confronto["equipe2"] and
                partida.equipe2 == confronto["equipe1"]
            )

            if equipes_correspondem:
                if confronto["vencedor"] is not None:
                    raise ValueError("Este confronto já possui vencedor.")

                vencedor = partida.vencedor()

                if vencedor is None:
                    raise ValueError("A partida não pode terminar empatada no mata-mata.")

                confronto["vencedor"] = vencedor

                if vencedor == confronto["equipe1"]:
                    eliminado = confronto["equipe2"]
                else:
                    eliminado = confronto["equipe1"]

                self._eliminados.append(eliminado)
                self._classificados.append(vencedor)

                return vencedor

        raise ValueError("A partida não corresponde a nenhum confronto atual.")

    def avancar_fase(self):
        if self._fase_atual == 0:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        if self.finalizado:
            raise ValueError("O mata-mata já foi encerrado.")

        confrontos = self._confrontos[self._fase_atual - 1]

        if not confrontos:
            raise ValueError("Não existem confrontos nesta fase.")

        for confronto in confrontos:
            if confronto["vencedor"] is None:
                raise ValueError("Ainda existem confrontos sem vencedor.")

        equipes = self._classificados.copy()

        if not equipes:
            raise ValueError("Não existem equipes classificadas.")

        if len(equipes) == 1:
            self._campeao = equipes[0]
            return

        self._classificados = []
        novos_confrontos = []

        if len(equipes) % 2 != 0:
            self._classificados.append(equipes.pop())

        for i in range(len(equipes) // 2):
            novos_confrontos.append({
                "equipe1": equipes[i],
                "equipe2": equipes[len(equipes) - 1 - i],
                "vencedor": None
            })

        if novos_confrontos:
            self._confrontos.append(novos_confrontos)
            self._fase_atual += 1

        elif len(self._classificados) == 1:
            self._campeao = self._classificados[0]

        else:
            raise ValueError("Não foi possível definir o campeão.")

    def atualizar_tabela(self):
        return None

    def mostrar_classificacao(self):
        print("\nMATA-MATA -", self.campeonato.nome)

        if not self._confrontos:
            print("Os confrontos ainda não foram gerados.")
            return

        for fase, confrontos in enumerate(self._confrontos, start=1):
            print(f"\nFASE {fase}")

            for confronto in confrontos:
                vencedor = confronto["vencedor"].nome if confronto["vencedor"] else "Pendente"
                print(
                    f"{confronto['equipe1'].nome} x "
                    f"{confronto['equipe2'].nome} | Vencedor: {vencedor}"
                )

        if self._campeao is not None:
            print("\nCampeão:", self._campeao.nome)