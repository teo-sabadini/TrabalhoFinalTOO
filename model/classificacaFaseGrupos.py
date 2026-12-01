from model.classificacao import Classificacao

class ClassificacaoFaseGrupos(Classificacao):
    def __init__(self, campeonato, quantidade_classificados=2):
        super().__init__(campeonato)

        if quantidade_classificados < 1:
            raise ValueError("Quantidade de classificados inválida.")

        self._quantidade_classificados = quantidade_classificados
        self._tabelas = {}
        self._classificados = {}

        for nome_grupo in campeonato.grupos:
            self._tabelas[nome_grupo] = {}

            for equipe in campeonato.grupos[nome_grupo]:
                self._tabelas[nome_grupo][equipe] = {
                    "jogos": 0,
                    "vitorias": 0,
                    "empates": 0,
                    "derrotas": 0,
                    "pontos": 0,
                    "gols_feitos": 0,
                    "gols_sofridos": 0,
                    "saldo": 0
                }

    @property
    def classificados(self):
        return self._classificados.copy()

    def atualizar_tabela(self):
        for nome_grupo in self._tabelas:
            for equipe in self._tabelas[nome_grupo]:
                self._tabelas[nome_grupo][equipe] = {
                    "jogos": 0,
                    "vitorias": 0,
                    "empates": 0,
                    "derrotas": 0,
                    "pontos": 0,
                    "gols_feitos": 0,
                    "gols_sofridos": 0,
                    "saldo": 0
                }

        for partida in self.campeonato.partidas:
            if partida.resultado is None:
                continue

            equipe1 = partida.equipe1
            equipe2 = partida.equipe2

            placar1, placar2 = partida.resultado

            for nome_grupo in self._tabelas:
                tabela = self._tabelas[nome_grupo]

                if equipe1 in tabela and equipe2 in tabela:
                    dados1 = tabela[equipe1]
                    dados2 = tabela[equipe2]

                    dados1["jogos"] += 1
                    dados2["jogos"] += 1

                    dados1["gols_feitos"] += placar1
                    dados1["gols_sofridos"] += placar2

                    dados2["gols_feitos"] += placar2
                    dados2["gols_sofridos"] += placar1

                    dados1["saldo"] += placar1 - placar2
                    dados2["saldo"] += placar2 - placar1

                    if placar1 > placar2:
                        dados1["vitorias"] += 1
                        dados2["derrotas"] += 1

                        if self.campeonato.modalidade == "Futebol":
                            dados1["pontos"] += 3

                    elif placar2 > placar1:
                        dados2["vitorias"] += 1
                        dados1["derrotas"] += 1

                        if self.campeonato.modalidade == "Futebol":
                            dados2["pontos"] += 3

                    else:
                        dados1["empates"] += 1
                        dados2["empates"] += 1

                        if self.campeonato.modalidade == "Futebol":
                            dados1["pontos"] += 1
                            dados2["pontos"] += 1

    def ordenar_equipes(self, equipes, tabela):
        ordenadas = []

        for equipe in equipes:
            posicao = 0

            for outra_equipe in ordenadas:
                dados1 = tabela[equipe]
                dados2 = tabela[outra_equipe]

                if self.campeonato.modalidade == "Futebol":
                    if dados1["pontos"] > dados2["pontos"]:
                        break

                    if dados1["pontos"] == dados2["pontos"]:
                        if dados1["saldo"] > dados2["saldo"]:
                            break

                        if dados1["saldo"] == dados2["saldo"]:
                            if dados1["gols_feitos"] > dados2["gols_feitos"]:
                                break

                else:
                    if dados1["vitorias"] > dados2["vitorias"]:
                        break

                    if dados1["vitorias"] == dados2["vitorias"]:
                        if dados1["saldo"] > dados2["saldo"]:
                            break

                posicao += 1

            ordenadas.insert(posicao, equipe)

        return ordenadas

    def definir_classificados(self):
        self.atualizar_tabela()
        self._classificados = {}

        for nome_grupo in self._tabelas:
            tabela = self._tabelas[nome_grupo]

            equipes = []

            for equipe in tabela:
                equipes.append(equipe)

            equipes = self.ordenar_equipes(equipes, tabela)

            classificados_grupo = []
            posicao = 1

            for equipe in equipes:
                if posicao > self._quantidade_classificados:
                    break

                classificados_grupo.append(equipe)
                posicao += 1

            self._classificados[nome_grupo] = classificados_grupo

        return self.classificados

    def mostrar_classificacao(self):
        self.atualizar_tabela()

        print("\nCLASSIFICAÇÃO -", self.campeonato.nome)

        for nome_grupo in self._tabelas:
            tabela = self._tabelas[nome_grupo]

            equipes = []

            for equipe in tabela:
                equipes.append(equipe)

            equipes = self.ordenar_equipes(equipes, tabela)

            print("\n", nome_grupo)
            print("-----------------------------------------------")

            posicao = 1

            for equipe in equipes:
                dados = tabela[equipe]

                if self.campeonato.modalidade == "Futebol":
                    print(
                        posicao, "-", equipe.nome,
                        "| PTS:", dados["pontos"],
                        "| J:", dados["jogos"],
                        "| V:", dados["vitorias"],
                        "| E:", dados["empates"],
                        "| D:", dados["derrotas"],
                        "| SG:", dados["saldo"]
                    )
                else:
                    print(
                        posicao, "-", equipe.nome,
                        "| J:", dados["jogos"],
                        "| V:", dados["vitorias"],
                        "| D:", dados["derrotas"],
                        "| SP:", dados["saldo"]
                    )

                posicao += 1

        self.definir_classificados()
