from model.classificacao import Classificacao

class ClassificacaoFutebol(Classificacao):
    def __init__(self, campeonato):
        super().__init__(campeonato)

        for equipe in campeonato.equipes:
            self._tabela[equipe] = {
                "jogos": 0,
                "vitorias": 0,
                "empates": 0,
                "derrotas": 0,
                "pontos": 0,
                "gols_feitos": 0,
                "gols_sofridos": 0,
                "saldo_gols": 0
            }

    def atualizar_tabela(self):
        for equipe in self._tabela:
            self._tabela[equipe] = {
                "jogos": 0,
                "vitorias": 0,
                "empates": 0,
                "derrotas": 0,
                "pontos": 0,
                "gols_feitos": 0,
                "gols_sofridos": 0,
                "saldo_gols": 0
            }

        for partida in self.campeonato.partidas:
            if partida.resultado is None:
                continue

            equipe1 = partida.equipe1
            equipe2 = partida.equipe2

            if equipe1 not in self._tabela or equipe2 not in self._tabela:
                raise ValueError("A partida possui equipe fora do campeonato.")

            placar1, placar2 = partida.resultado

            dados1 = self._tabela[equipe1]
            dados2 = self._tabela[equipe2]

            dados1["jogos"] += 1
            dados2["jogos"] += 1

            dados1["gols_feitos"] += placar1
            dados1["gols_sofridos"] += placar2

            dados2["gols_feitos"] += placar2
            dados2["gols_sofridos"] += placar1

            if placar1 > placar2:
                dados1["vitorias"] += 1
                dados1["pontos"] += 3
                dados2["derrotas"] += 1

            elif placar2 > placar1:
                dados2["vitorias"] += 1
                dados2["pontos"] += 3
                dados1["derrotas"] += 1

            else:
                dados1["empates"] += 1
                dados2["empates"] += 1
                dados1["pontos"] += 1
                dados2["pontos"] += 1

        for dados in self._tabela.values():
            dados["saldo_gols"] = dados["gols_feitos"] - dados["gols_sofridos"]

    def mostrar_classificacao(self):
        if not self._tabela:
            print("Nenhuma equipe cadastrada na classificação.")
            return

        self.atualizar_tabela()

        equipes = []

        for equipe in self._tabela:
            equipes.append(equipe)

        for i in range(0, len(equipes)):
            for j in range(i + 1, len(equipes)):
                dados1 = self._tabela[equipes[i]]
                dados2 = self._tabela[equipes[j]]

                if dados2["pontos"] > dados1["pontos"]:
                    equipes[i], equipes[j] = equipes[j], equipes[i]

                elif dados2["pontos"] == dados1["pontos"]:
                    if dados2["saldo_gols"] > dados1["saldo_gols"]:
                        equipes[i], equipes[j] = equipes[j], equipes[i]

                    elif dados2["saldo_gols"] == dados1["saldo_gols"]:
                        if dados2["gols_feitos"] > dados1["gols_feitos"]:
                            equipes[i], equipes[j] = equipes[j], equipes[i]

        print("\nCLASSIFICAÇÃO -", self.campeonato.nome)
        print("-----------------------------------------------")

        posicao = 1

        for equipe in equipes:
            dados = self._tabela[equipe]

            print(
                posicao, "-", equipe.nome,
                "| PTS:", dados["pontos"],
                "| J:", dados["jogos"],
                "| V:", dados["vitorias"],
                "| E:", dados["empates"],
                "| D:", dados["derrotas"],
                "| SG:", dados["saldo_gols"]
            )

            posicao += 1
