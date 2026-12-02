from model.classificacao import Classificacao

class ClassificacaoBasquete(Classificacao):
    def __init__(self, campeonato):
        super().__init__(campeonato)

        for equipe in campeonato.equipes:
            self._tabela[equipe] = {
                "jogos": 0,
                "vitorias": 0,
                "derrotas": 0,
                "pontos_marcados": 0,
                "pontos_sofridos": 0,
                "saldo": 0
            }

    def atualizar_tabela(self):
        for equipe in self._tabela:
            self._tabela[equipe] = {
                "jogos": 0,
                "vitorias": 0,
                "derrotas": 0,
                "pontos_marcados": 0,
                "pontos_sofridos": 0,
                "saldo": 0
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

            dados1["pontos_marcados"] += placar1
            dados1["pontos_sofridos"] += placar2

            dados2["pontos_marcados"] += placar2
            dados2["pontos_sofridos"] += placar1

            if placar1 > placar2:
                dados1["vitorias"] += 1
                dados2["derrotas"] += 1
            else:
                dados2["vitorias"] += 1
                dados1["derrotas"] += 1

        for dados in self._tabela.values():
            dados["saldo"] = (
                dados["pontos_marcados"] - dados["pontos_sofridos"]
            )

    def mostrar_classificacao(self):
        self.atualizar_tabela()

        if not self._tabela:
            print("Nenhuma equipe cadastrada na classificação.")
            return

        equipes = []

        for equipe in self._tabela:
            equipes.append(equipe)

        for i in range(0, len(equipes)):
            for j in range(i + 1, len(equipes)):
                dados1 = self._tabela[equipes[i]]
                dados2 = self._tabela[equipes[j]]

                if dados2["vitorias"] > dados1["vitorias"]:
                    equipes[i], equipes[j] = equipes[j], equipes[i]

                elif dados2["vitorias"] == dados1["vitorias"]:
                    if dados2["saldo"] > dados1["saldo"]:
                        equipes[i], equipes[j] = equipes[j], equipes[i]

        print("\nCLASSIFICAÇÃO -", self.campeonato.nome)
        print("-----------------------------------------------")

        posicao = 1

        for equipe in equipes:
            dados = self._tabela[equipe]

            print(
                posicao, "-", equipe.nome,
                "| V:", dados["vitorias"],
                "| D:", dados["derrotas"],
                "| Saldo:", dados["saldo"]
            )

            posicao += 1