#Equipes
from model.equipeFutebol import EquipeFutebol
from model.equipeBasquete import EquipeBasquete

#Partidas
from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete
from model.fabricaPartida import FabricaPartida

#Classificação
from model.classificacaoBasquete import ClassificacaoBasquete
from model.classificacaoPontosCorridos import ClassificacaoPontosCorridos
from model.classificacaFaseGrupos import ClassificacaoFaseGrupos
from model.classificacaoMataMata import ClassificacaoMataMata

class Campeonato:
    def __init__(self, nome, modalidade, formato, quantidade_classificados=2):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do campeonato é inválido.")

        if modalidade not in ["Futebol", "Basquete"]:
            raise ValueError("Modalidade não reconhecida.")

        formatos = [
            "Mata-mata",
            "Fase de grupos",
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos",
            "Pontos corridos",
            "Pontos corridos + Mata-mata"
        ]

        if formato not in formatos:
            raise ValueError("Formato de campeonato inválido.")

        if not isinstance(quantidade_classificados, int) or isinstance(quantidade_classificados, bool) or quantidade_classificados < 1:
            raise ValueError("Quantidade de classificados inválida.")

        self._nome = nome.strip()
        self._modalidade = modalidade
        self._formato = formato
        self._quantidade_classificados = quantidade_classificados
        self._equipes = []
        self._partidas = []
        self._partidas_mata_mata = []
        self._grupos = {}
        self._status = "Campeonato não iniciado"
        self._classificacao = None
        self._mata_mata = None

    @property
    def nome(self):
        return self._nome

    @property
    def modalidade(self):
        return self._modalidade

    @property
    def formato(self):
        return self._formato

    @property
    def equipes(self):
        return self._equipes.copy()

    @property
    def partidas(self):
        return self._partidas.copy()

    @property
    def partidas_mata_mata(self):
        return self._partidas_mata_mata.copy()

    @property
    def status(self):
        return self._status

    @property
    def grupos(self):
        copia = {}

        for nome_grupo in self._grupos:
            copia[nome_grupo] = self._grupos[nome_grupo].copy()

        return copia

    @property
    def classificacao(self):
        return self._classificacao

    @property
    def mata_mata(self):
        return self._mata_mata

    @property
    def quantidade_classificados(self):
        return self._quantidade_classificados

    def adicionar_equipe(self, equipe):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível adicionar equipes após o início.")

        if self._modalidade == "Futebol":
            if not isinstance(equipe, EquipeFutebol):
                raise TypeError("Este campeonato aceita somente equipes de futebol.")

        elif self._modalidade == "Basquete":
            if not isinstance(equipe, EquipeBasquete):
                raise TypeError("Este campeonato aceita somente equipes de basquete.")

        if equipe in self._equipes:
            raise ValueError("Esta equipe já está cadastrada no campeonato.")

        self._equipes.append(equipe)

    def remover_equipe(self, equipe):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível remover equipes após o início.")

        if equipe not in self._equipes:
            raise ValueError("Equipe não encontrada.")

        for partida in self._partidas:
            if equipe == partida.equipe1 or equipe == partida.equipe2:
                raise ValueError("A equipe possui partidas cadastradas.")

        for nome_grupo in self._grupos:
            if equipe in self._grupos[nome_grupo]:
                raise ValueError("A equipe está cadastrada em um grupo.")

        self._equipes.remove(equipe)

    def adicionar_partida(self, partida):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível adicionar partidas após o início.")

        if self._modalidade == "Futebol":
            if not isinstance(partida, PartidaFutebol):
                raise TypeError("Este campeonato aceita somente partidas de futebol.")

        elif self._modalidade == "Basquete":
            if not isinstance(partida, PartidaBasquete):
                raise TypeError("Este campeonato aceita somente partidas de basquete.")

        if partida.equipe1 == partida.equipe2:
            raise ValueError("Uma equipe não pode jogar contra ela mesma.")

        if partida.equipe1 not in self._equipes or partida.equipe2 not in self._equipes:
            raise ValueError("As duas equipes precisam estar cadastradas.")

        if partida in self._partidas:
            raise ValueError("Esta partida já está cadastrada.")

        self._partidas.append(partida)

    def encerrar_campeonato(self):
        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato não está em andamento.")

        for partida in self._partidas:
            if partida.resultado is None:
                raise ValueError("Ainda existem partidas sem resultado.")

        formatos_mata_mata = [
            "Mata-mata",
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos",
            "Pontos corridos + Mata-mata"
        ]

        if self._formato in formatos_mata_mata:
            if self._mata_mata is None:
                raise ValueError("O mata-mata ainda não foi iniciado.")

            if not self._mata_mata.finalizado:
                raise ValueError("O mata-mata ainda não terminou.")

        self._status = "Campeonato encerrado"

    def listar_equipes(self):
        if not self._equipes:
            print("Nenhuma equipe cadastrada.")
            return

        for equipe in self._equipes:
            print(equipe.nome)

    def listar_partidas(self):
        if not self._partidas and not self._partidas_mata_mata:
            print("Nenhuma partida cadastrada.")
            return

        for partida in self._partidas:
            print(partida)

        for partida in self._partidas_mata_mata:
            print(f"{partida} (mata-mata)")

    def criar_grupo(self, nome):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível criar grupos após o início.")

        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome do grupo inválido.")

        nome = nome.strip()

        if nome in self._grupos:
            raise ValueError("Este grupo já existe.")

        self._grupos[nome] = []

    def adicionar_equipe_grupo(self, nome_grupo, equipe):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível alterar grupos após o início.")

        if nome_grupo not in self._grupos:
            raise ValueError("Grupo não encontrado.")

        if equipe not in self._equipes:
            raise ValueError("Equipe não cadastrada no campeonato.")

        if equipe in self._grupos[nome_grupo]:
            raise ValueError("Equipe já cadastrada neste grupo.")

        for outro_grupo in self._grupos:
            if equipe in self._grupos[outro_grupo]:
                raise ValueError("A equipe já pertence a outro grupo.")

        self._grupos[nome_grupo].append(equipe)

    def listar_grupos(self):
        if not self._grupos:
            print("Nenhum grupo cadastrado.")
            return

        for nome_grupo in self._grupos:
            print(nome_grupo)
            print("--------------------")

            for equipe in self._grupos[nome_grupo]:
                print(equipe.nome)

    def criar_classificacao(self):
        if self._classificacao is not None:
            return self._classificacao

        if self._formato == "Mata-mata":
            self._classificacao = ClassificacaoMataMata(self)

        elif self._formato in [
            "Fase de grupos",
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos"
        ]:
            self._classificacao = ClassificacaoFaseGrupos(
                self, self._quantidade_classificados
            )

        elif self._formato in [
            "Pontos corridos",
            "Pontos corridos + Mata-mata"
        ]:
            if self._modalidade == "Futebol":
                self._classificacao = ClassificacaoPontosCorridos(self)

            elif self._modalidade == "Basquete":
                self._classificacao = ClassificacaoBasquete(self)

        return self._classificacao

    def _grupo_da_equipe(self, equipe):
        for nome_grupo in self._grupos:
            if equipe in self._grupos[nome_grupo]:
                return nome_grupo

        return None

    def _validar_grupos(self):
        if not self._grupos:
            raise ValueError("O campeonato precisa ter grupos cadastrados.")

        equipes_nos_grupos = []

        for nome_grupo in self._grupos:
            if not self._grupos[nome_grupo]:
                raise ValueError("Não podem existir grupos vazios.")

            for equipe in self._grupos[nome_grupo]:
                if equipe in equipes_nos_grupos:
                    raise ValueError("Uma equipe não pode estar em mais de um grupo.")

                equipes_nos_grupos.append(equipe)

        for equipe in self._equipes:
            if equipe not in equipes_nos_grupos:
                raise ValueError("Todas as equipes precisam estar em um grupo.")

        for equipe in equipes_nos_grupos:
            if equipe not in self._equipes:
                raise ValueError("Existem equipes nos grupos que não pertencem ao campeonato.")

        for partida in self._partidas:
            grupo1 = self._grupo_da_equipe(partida.equipe1)
            grupo2 = self._grupo_da_equipe(partida.equipe2)

            if grupo1 is None or grupo2 is None:
                raise ValueError("As equipes da partida precisam pertencer a um grupo.")

            if grupo1 != grupo2:
                raise ValueError("Uma partida da fase de grupos deve ocorrer entre equipes do mesmo grupo.")

    def iniciar_campeonato(self):
        if self._status != "Campeonato não iniciado":
            raise ValueError("O campeonato já foi iniciado.")

        if len(self._equipes) < 2:
            raise ValueError("O campeonato precisa ter pelo menos duas equipes.")

        if self._formato != "Mata-mata" and not self._partidas:
            raise ValueError("O campeonato precisa ter partidas cadastradas.")

        formatos_grupos = [
            "Fase de grupos",
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos"
        ]

        if self._formato in formatos_grupos:
            self._validar_grupos()

        if self._formato in [
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos"
        ]:
            if len(self._grupos) % 2 != 0:
                raise ValueError("O mata-mata com grupos precisa ter uma quantidade par de grupos.")

            for nome_grupo in self._grupos:
                if len(self._grupos[nome_grupo]) < self._quantidade_classificados:
                    raise ValueError("Um grupo não possui equipes suficientes para classificar.")

        if self._formato == "Pontos corridos + Mata-mata":
            if self._quantidade_classificados < 2:
                raise ValueError("São necessários pelo menos dois classificados.")

            if self._quantidade_classificados > len(self._equipes):
                raise ValueError("Não existem equipes suficientes para classificar.")

        if self._classificacao is None:
            self.criar_classificacao()

        self._status = "Campeonato em andamento"

        if self._formato == "Mata-mata":
            self._mata_mata = self._classificacao

            try:
                self._mata_mata.iniciar_mata_mata()
            except Exception:
                self._mata_mata = None
                self._status = "Campeonato não iniciado"
                raise

    def atualizar_classificacao(self):
        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato precisa estar em andamento.")

        if self._classificacao is None:
            raise ValueError("A classificação ainda não foi criada.")

        if self._formato == "Mata-mata":
            raise ValueError("O mata-mata direto não possui tabela de classificação.")

        self._classificacao.atualizar_tabela()

    def iniciar_mata_mata(self):
        formatos_com_mata_mata = [
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos",
            "Pontos corridos + Mata-mata"
        ]

        if self._formato not in formatos_com_mata_mata:
            raise ValueError("Este campeonato não possui uma fase de mata-mata.")

        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato precisa estar em andamento.")

        if self._mata_mata is not None:
            raise ValueError("O mata-mata já foi iniciado.")

        if self._classificacao is None:
            raise ValueError("A classificação ainda não foi criada.")

        for partida in self._partidas:
            if partida.resultado is None:
                raise ValueError("Ainda existem partidas sem resultado.")

        if self._formato in [
            "Fase de grupos + Mata-mata",
            "Mata-mata + Fase de grupos"
        ]:
            self._classificacao.atualizar_tabela()
            self._classificacao.definir_classificados()

            classificados = self._classificacao.classificados

            novo_mata_mata = ClassificacaoMataMata(self)
            novo_mata_mata.iniciar_mata_mata(classificados)

            self._mata_mata = novo_mata_mata

            return classificados

        self._classificacao.atualizar_tabela()

        tabela = self._classificacao.tabela
        ordenadas = []

        for equipe in tabela:
            posicao = 0

            for outra in ordenadas:
                dados1 = tabela[equipe]
                dados2 = tabela[outra]

                if self._modalidade == "Futebol":
                    if dados1["pontos"] > dados2["pontos"]:
                        break

                    if dados1["pontos"] == dados2["pontos"]:
                        if dados1["saldo_gols"] > dados2["saldo_gols"]:
                            break

                        if dados1["saldo_gols"] == dados2["saldo_gols"]:
                            if dados1["gols_feitos"] > dados2["gols_feitos"]:
                                break

                else:
                    if dados1["vitorias"] > dados2["vitorias"]:
                        break

                    if dados1["vitorias"] == dados2["vitorias"]:
                        if dados1["saldo"] > dados2["saldo"]:
                            break

                        if dados1["saldo"] == dados2["saldo"]:
                            if dados1["pontos_marcados"] > dados2["pontos_marcados"]:
                                break

                posicao += 1

            ordenadas.insert(posicao, equipe)

        if self._quantidade_classificados > len(ordenadas):
            raise ValueError("Não existem equipes suficientes para classificar.")

        classificados = ordenadas[:self._quantidade_classificados]

        novo_mata_mata = ClassificacaoMataMata(self)
        novo_mata_mata.iniciar_mata_mata(classificados)

        self._mata_mata = novo_mata_mata

        return classificados

    def registrar_vencedor(self, partida):
        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato não está em andamento.")

        if self._mata_mata is None:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        if self._modalidade == "Futebol":
            if not isinstance(partida, PartidaFutebol):
                raise TypeError("É necessário informar uma partida de futebol.")

        elif self._modalidade == "Basquete":
            if not isinstance(partida, PartidaBasquete):
                raise TypeError("É necessário informar uma partida de basquete.")

        vencedor = self._mata_mata.registrar_vencedor(partida)
        self._partidas_mata_mata.append(partida)

        return vencedor

    def avancar_fase(self):
        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato não está em andamento.")

        if self._mata_mata is None:
            raise ValueError("O mata-mata ainda não foi iniciado.")

        return self._mata_mata.avancar_fase()

    def __str__(self):
        return (
            f"Campeonato: {self.nome}\n"
            f"Modalidade: {self.modalidade}\n"
            f"Formato: {self.formato}\n"
            f"Equipes: {len(self._equipes)}\n"
            f"Partidas: {len(self._partidas)}\n"
            f"Status: {self.status}"
        )