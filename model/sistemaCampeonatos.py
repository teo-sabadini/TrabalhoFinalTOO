from model.campeonatos import Campeonato
from model.fabricaPartida import FabricaPartida

class SistemaCampeonatos:

    def __init__(self):
        self._campeonatos = []

    @property
    def campeonatos(self):
        return self._campeonatos.copy()

    def _validar_campeonato(self, campeonato):
        if campeonato not in self._campeonatos:
            raise ValueError("Campeonato não cadastrado no sistema.")

    def criar_campeonato(self, nome, modalidade, formato, quantidade_classificados=2):
        campeonato = Campeonato(
            nome,
            modalidade,
            formato,
            quantidade_classificados
        )
        self._campeonatos.append(campeonato)
        return campeonato

    def listar_campeonatos(self):
        if not self._campeonatos:
            print("Nenhum campeonato cadastrado.")
            return

        for indice, campeonato in enumerate(self._campeonatos, start=1):
            print(f"\n{indice} - {campeonato.nome}")
            print(campeonato)

    def adicionar_equipe(self, campeonato, equipe):
        self._validar_campeonato(campeonato)
        campeonato.adicionar_equipe(equipe)

    def adicionar_jogador(self, campeonato, equipe, jogador):
        self._validar_campeonato(campeonato)

        if equipe not in campeonato.equipes:
            raise ValueError("Equipe não cadastrada neste campeonato.")

        equipe.adicionar_jogador(jogador)

    def criar_grupo(self, campeonato, nome):
        self._validar_campeonato(campeonato)
        campeonato.criar_grupo(nome)

    def adicionar_equipe_grupo(self, campeonato, nome_grupo, equipe):
        self._validar_campeonato(campeonato)

        if equipe not in campeonato.equipes:
            raise ValueError("Equipe não cadastrada neste campeonato.")

        campeonato.adicionar_equipe_grupo(nome_grupo, equipe)

    def criar_partida(self, campeonato, equipe1, equipe2):
        self._validar_campeonato(campeonato)

        partida = FabricaPartida.criar_partida(
            campeonato.modalidade,
            equipe1,
            equipe2
        )

        campeonato.adicionar_partida(partida)
        return partida

    def iniciar_campeonato(self, campeonato):
        self._validar_campeonato(campeonato)
        campeonato.iniciar_campeonato()

    def registrar_resultado(self, campeonato, partida, placar1, placar2):
        self._validar_campeonato(campeonato)

        if partida not in campeonato.partidas:
            raise ValueError("Partida não cadastrada no campeonato.")

        partida.registrar_resultado(placar1, placar2)

        if campeonato.classificacao is not None:
            if campeonato.formato != "Mata-mata":
                campeonato.atualizar_classificacao()

    def iniciar_mata_mata(self, campeonato):
        self._validar_campeonato(campeonato)
        return campeonato.iniciar_mata_mata()

    def registrar_vencedor(self, campeonato, partida):
        self._validar_campeonato(campeonato)
        return campeonato.registrar_vencedor(partida)

    def avancar_fase(self, campeonato):
        self._validar_campeonato(campeonato)
        return campeonato.avancar_fase()

    def encerrar_campeonato(self, campeonato):
        self._validar_campeonato(campeonato)
        campeonato.encerrar_campeonato()

    def mostrar_classificacao(self, campeonato):
        self._validar_campeonato(campeonato)

        if campeonato.classificacao is None:
            raise ValueError("Classificação ainda não criada.")

        campeonato.classificacao.mostrar_classificacao()