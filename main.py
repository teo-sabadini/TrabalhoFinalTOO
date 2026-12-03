#Jogador
from model.jogador import Jogador
from model.jogadorBasquete import JogadorBasquete
from model.jogadorFutebol import JogadorFutebol

#Equipe
from model.equipe import Equipe
from model.equipeBasquete import EquipeBasquete
from model.equipeFutebol import EquipeFutebol

#Partida
from model.partida import Partida
from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete

#Estatísticas
from model.estatistica import Estatisticas

from model.estatisticaEquipe import EstatisticasEquipe
from model.estatisticaEquipeBasquete import EstatisticasEquipeBasquete
from model.estatisticaEquipeFutebol import EstatisticasEquipeFutebol

from model.estatisticaJogador import EstatisticasJogador
from model.estatisticaJogadorBasquete import EstatisticasJogadorBasquete
from model.estatisticasJogadorFutebol import EstatisticasJogadorFutebol

#Campeonatos
from model.campeonatos import Campeonato

#Classificação
from model.classificacao import Classificacao
from model.classificacaoFutebol import ClassificacaoFutebol
from model.classificacaoBasquete import ClassificacaoBasquete
from model.classificacaoPontosCorridos import ClassificacaoPontosCorridos
from model.classificacaFaseGrupos import ClassificacaoFaseGrupos
from model.classificacaoMataMata import ClassificacaoMataMata 

#Padrões
from model.sistemaCampeonatos import SistemaCampeonatos
from model.fabricaPartida import FabricaPartida

def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("O campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=None):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"Digite um número maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_decimal(mensagem, minimo=None):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if minimo is not None and valor < minimo:
                print(f"Digite um valor maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Digite um número válido.")


def ler_opcao(mensagem, minimo, maximo):
    while True:
        opcao = ler_inteiro(mensagem)
        if minimo <= opcao <= maximo:
            return opcao
        print("Opção inválida.")


def selecionar_equipe(campeonato):
    equipes = campeonato.equipes

    if not equipes:
        print("Nenhuma equipe cadastrada.")
        return None

    print("\nEquipes cadastradas:")
    for indice, equipe in enumerate(equipes, start=1):
        print(f"{indice} - {equipe.nome}")

    opcao = ler_opcao("Selecione a equipe (0 para voltar): ", 0, len(equipes))
    if opcao == 0:
        return None

    return equipes[opcao - 1]


def cadastrar_jogador(sistema, campeonato, equipe):
    print("\n========== CADASTRAR JOGADOR ==========")

    nome = ler_texto("Nome do jogador: ")
    numero = ler_inteiro("Número da camisa: ", 1)
    posicao = ler_texto("Posição: ")

    try:
        if campeonato.modalidade == "Futebol":
            print("\nPé dominante:")
            print("1 - Direito")
            print("2 - Esquerdo")
            print("3 - Ambidestro")

            opcao = ler_opcao("Escolha: ", 1, 3)
            pes = ["Direito", "Esquerdo", "Ambidestro"]
            pe_dominante = pes[opcao - 1]
            peso = ler_decimal("Peso (kg): ", 0.1)

            jogador = JogadorFutebol(
                nome, numero, posicao, pe_dominante, peso
            )

        else:
            altura = ler_decimal("Altura (m): ", 0.1)
            peso = ler_decimal("Peso (kg): ", 0.1)

            jogador = JogadorBasquete(
                nome, numero, posicao, altura, peso
            )

        sistema.adicionar_jogador(campeonato, equipe, jogador)
        print("Jogador cadastrado com sucesso!")

    except (ValueError, TypeError) as erro:
        print(f"Erro ao cadastrar jogador: {erro}")


def cadastrar_equipe(sistema, campeonato):
    print("\n========== CADASTRAR EQUIPE ==========")
    nome = ler_texto("Nome da equipe: ")

    try:
        if campeonato.modalidade == "Futebol":
            equipe = EquipeFutebol(nome)
        else:
            equipe = EquipeBasquete(nome)

        sistema.adicionar_equipe(campeonato, equipe)
        print(f"\nEquipe {equipe.nome} cadastrada com sucesso!")

        while True:
            opcao = input("Deseja cadastrar um jogador nesta equipe? (s/n): ").strip().lower()
            if opcao == "s":
                cadastrar_jogador(sistema, campeonato, equipe)
            elif opcao == "n":
                break
            else:
                print("Digite s ou n.")

    except (ValueError, TypeError) as erro:
        print(f"Erro ao cadastrar equipe: {erro}")


def listar_equipes(campeonato):
    equipes = campeonato.equipes

    if not equipes:
        print("\nNenhuma equipe cadastrada.")
        return

    print("\n========== EQUIPES E JOGADORES ==========")
    for indice, equipe in enumerate(equipes, start=1):
        print(f"\n{indice} - {equipe.nome}")
        if equipe.jogadores:
            for jogador in equipe.jogadores:
                print(f"   {jogador}")
        else:
            print("   Nenhum jogador cadastrado.")


def gerenciar_equipe(sistema, campeonato):
    equipe = selecionar_equipe(campeonato)
    if equipe is None:
        return

    while True:
        print(f"\n========== EQUIPE: {equipe.nome} ==========")
        print("1 - Adicionar jogador")
        print("2 - Listar jogadores")
        print("3 - Remover jogador")
        print("0 - Voltar")

        opcao = ler_opcao("Escolha: ", 0, 3)

        if opcao == 1:
            cadastrar_jogador(sistema, campeonato, equipe)

        elif opcao == 2:
            equipe.listar_jogadores()

        elif opcao == 3:
            jogadores = equipe.jogadores
            if not jogadores:
                print("Esta equipe não possui jogadores.")
                continue

            for indice, jogador in enumerate(jogadores, start=1):
                print(f"{indice} - {jogador}")

            escolha = ler_opcao("Jogador para remover (0 para voltar): ", 0, len(jogadores))
            if escolha != 0:
                equipe.remover_jogador(jogadores[escolha - 1])
                print("Jogador removido.")

        elif opcao == 0:
            break


def criar_grupo(sistema, campeonato):
    nome = ler_texto("Nome do grupo (ex.: Grupo A): ")
    sistema.criar_grupo(campeonato, nome)
    print("Grupo criado com sucesso.")


def adicionar_equipe_grupo(sistema, campeonato):
    grupos = list(campeonato.grupos.keys())
    if not grupos:
        print("Nenhum grupo cadastrado.")
        return

    print("\nGrupos:")
    for indice, nome in enumerate(grupos, start=1):
        print(f"{indice} - {nome}")

    escolha = ler_opcao("Selecione o grupo (0 para voltar): ", 0, len(grupos))
    if escolha == 0:
        return

    equipe = selecionar_equipe(campeonato)
    if equipe is None:
        return

    sistema.adicionar_equipe_grupo(campeonato, grupos[escolha - 1], equipe)
    print("Equipe adicionada ao grupo.")


def criar_partida(sistema, campeonato):
    if len(campeonato.equipes) < 2:
        print("Cadastre pelo menos duas equipes.")
        return

    print("\nSelecione a primeira equipe:")
    equipe1 = selecionar_equipe(campeonato)
    if equipe1 is None:
        return

    print("\nSelecione a segunda equipe:")
    equipe2 = selecionar_equipe(campeonato)
    if equipe2 is None:
        return

    partida = sistema.criar_partida(campeonato, equipe1, equipe2)
    print("\nPartida cadastrada:")
    print(partida)


def registrar_resultado(sistema, campeonato):
    partidas = campeonato.partidas
    pendentes = [p for p in partidas if p.resultado is None]

    if not pendentes:
        print("Não existem partidas pendentes.")
        return

    print("\nPartidas pendentes:")
    for indice, partida in enumerate(pendentes, start=1):
        print(f"{indice} - {partida}")

    escolha = ler_opcao("Selecione a partida (0 para voltar): ", 0, len(pendentes))
    if escolha == 0:
        return

    partida = pendentes[escolha - 1]
    print(f"\n{partida.equipe1.nome} x {partida.equipe2.nome}")

    placar1 = ler_inteiro(f"Placar do(a) {partida.equipe1.nome}: ", 0)
    placar2 = ler_inteiro(f"Placar do(a) {partida.equipe2.nome}: ", 0)

    sistema.registrar_resultado(campeonato, partida, placar1, placar2)
    print("Resultado registrado com sucesso.")


def registrar_resultado_mata_mata(sistema, campeonato):
    mata_mata = campeonato.mata_mata
    if mata_mata is None:
        print("O mata-mata ainda não foi iniciado.")
        return

    confrontos = mata_mata.confrontos[-1]
    pendentes = [c for c in confrontos if c["vencedor"] is None]

    if not pendentes:
        print("Todos os confrontos desta fase já possuem vencedor.")
        return

    print("\nConfrontos da fase atual:")
    for indice, confronto in enumerate(pendentes, start=1):
        print(
            f"{indice} - {confronto['equipe1'].nome} x "
            f"{confronto['equipe2'].nome}"
        )

    escolha = ler_opcao("Selecione o confronto (0 para voltar): ", 0, len(pendentes))
    if escolha == 0:
        return

    confronto = pendentes[escolha - 1]
    partida = FabricaPartida.criar_partida(
        campeonato.modalidade,
        confronto["equipe1"],
        confronto["equipe2"]
    )

    placar1 = ler_inteiro(f"Placar do(a) {partida.equipe1.nome}: ", 0)
    placar2 = ler_inteiro(f"Placar do(a) {partida.equipe2.nome}: ", 0)
    partida.registrar_resultado(placar1, placar2)

    vencedor = sistema.registrar_vencedor(campeonato, partida)
    print(f"Vencedor do confronto: {vencedor.nome}")


def criar_campeonato(sistema):
    print("\n========== NOVO CAMPEONATO ==========")
    nome = ler_texto("Nome do campeonato: ")

    print("\nModalidade:")
    print("1 - Futebol")
    print("2 - Basquete")
    modalidade = "Futebol" if ler_opcao("Escolha: ", 1, 2) == 1 else "Basquete"

    formatos = [
        "Mata-mata",
        "Fase de grupos",
        "Fase de grupos + Mata-mata",
        "Mata-mata + Fase de grupos",
        "Pontos corridos",
        "Pontos corridos + Mata-mata"
    ]

    print("\nFormato:")
    for indice, formato in enumerate(formatos, start=1):
        print(f"{indice} - {formato}")

    formato = formatos[ler_opcao("Escolha: ", 1, len(formatos)) - 1]

    quantidade = 2
    if formato in [
        "Fase de grupos + Mata-mata",
        "Mata-mata + Fase de grupos",
        "Pontos corridos + Mata-mata"
    ]:
        quantidade = ler_inteiro("Quantidade de classificados por grupo/para o mata-mata: ", 1)

    try:
        campeonato = sistema.criar_campeonato(
            nome, modalidade, formato, quantidade
        )
        print("\nCampeonato criado com sucesso!")
        menu_campeonato(sistema, campeonato)

    except (ValueError, TypeError) as erro:
        print(f"Erro ao criar campeonato: {erro}")


DESCRICAO_FORMATOS = {
    "Mata-mata": "Eliminatórias diretas. Cadastre as equipes, inicie o campeonato e registre os confrontos fase a fase até sair o campeão.",
    "Fase de grupos": "Equipes divididas em grupos. Crie grupos, distribua as equipes, crie as partidas dentro de cada grupo e registre os resultados.",
    "Fase de grupos + Mata-mata": "Fase de grupos seguida de eliminatórias com os melhores de cada grupo.",
    "Mata-mata + Fase de grupos": "Mesma estrutura de grupos + eliminatórias: os classificados de cada grupo seguem para o mata-mata.",
    "Pontos corridos": "Todos jogam contra todos e vence quem somar mais pontos. Crie as partidas e registre os resultados.",
    "Pontos corridos + Mata-mata": "Pontos corridos; os melhores colocados disputam um mata-mata final.",
}


def _formato_usa_grupos(campeonato):
    return "grupos" in campeonato.formato


def _formato_tem_mata_mata(campeonato):
    return "Mata-mata" in campeonato.formato


def _formato_direto(campeonato):
    return campeonato.formato == "Mata-mata"


def _nao_iniciado(campeonato):
    return campeonato.status == "Campeonato não iniciado"


def _em_andamento(campeonato):
    return campeonato.status == "Campeonato em andamento"


def proximo_passo(campeonato):
    if campeonato.status == "Campeonato encerrado":
        return "Campeonato encerrado."

    if _nao_iniciado(campeonato):
        if len(campeonato.equipes) < 2:
            return "Cadastre pelo menos 2 equipes."
        if _formato_usa_grupos(campeonato) and not campeonato.grupos:
            return "Crie os grupos e distribua as equipes."
        if not _formato_direto(campeonato) and not campeonato.partidas:
            return "Crie as partidas da fase regular."
        return "Tudo pronto: inicie o campeonato."

    mata_mata = campeonato.mata_mata
    pendentes = [p for p in campeonato.partidas if p.resultado is None]

    if mata_mata is None:
        if pendentes:
            return f"Registre os resultados ({len(pendentes)} partida(s) pendente(s))."
        if _formato_tem_mata_mata(campeonato):
            return "Fase regular concluída: inicie o mata-mata."
        return "Todos os resultados registrados: encerre o campeonato."

    if mata_mata.campeao is not None:
        return f"Campeão: {mata_mata.campeao.nome}. Você já pode encerrar o campeonato."

    return "Registre os confrontos da fase atual e avance a fase."


def mostrar_formato(campeonato):
    print("\n========== FORMATO DO CAMPEONATO ==========")
    print(f"Formato: {campeonato.formato}")
    print(DESCRICAO_FORMATOS.get(campeonato.formato, ""))
    if _formato_tem_mata_mata(campeonato) and not _formato_direto(campeonato):
        print(f"Classificados para o mata-mata: {campeonato.quantidade_classificados}")
    print(f"Próximo passo: {proximo_passo(campeonato)}")


def iniciar_mata_mata_menu(sistema, campeonato):
    classificados = sistema.iniciar_mata_mata(campeonato)
    print("Mata-mata iniciado! Classificados:")
    if isinstance(classificados, dict):
        for grupo, equipes in classificados.items():
            print(grupo + ": " + ", ".join(e.nome for e in equipes))
    elif classificados is not None:
        print(", ".join(e.nome for e in classificados))


def avancar_fase_menu(sistema, campeonato):
    sistema.avancar_fase(campeonato)
    if campeonato.mata_mata.campeao is not None:
        print(f"Campeão definido: {campeonato.mata_mata.campeao.nome}")
    else:
        print("Próxima fase criada.")


def _executar(acao):
    try:
        acao()
    except (ValueError, TypeError, AttributeError) as erro:
        print(f"\nNão foi possível realizar a operação: {erro}")


def _rodar_menu(titulo, montar_opcoes, cabecalho=None):
    while True:
        opcoes = montar_opcoes()

        print(f"\n========== {titulo} ==========")
        if cabecalho is not None:
            print(cabecalho())

        for indice, (rotulo, _) in enumerate(opcoes, start=1):
            print(f"{indice} - {rotulo}")
        print("0 - Voltar")

        escolha = ler_opcao("Escolha: ", 0, len(opcoes))
        if escolha == 0:
            return
        _executar(opcoes[escolha - 1][1])


def submenu_equipes(sistema, campeonato):
    def opcoes():
        lista = []
        if _nao_iniciado(campeonato):
            lista.append(("Adicionar equipe (e jogadores)", lambda: cadastrar_equipe(sistema, campeonato)))
        lista.append(("Listar equipes e jogadores", lambda: listar_equipes(campeonato)))
        lista.append(("Gerenciar jogadores de uma equipe", lambda: gerenciar_equipe(sistema, campeonato)))
        return lista

    _rodar_menu("EQUIPES E JOGADORES", opcoes)


def submenu_grupos(sistema, campeonato):
    def opcoes():
        lista = []
        if _nao_iniciado(campeonato):
            lista.append(("Criar grupo", lambda: criar_grupo(sistema, campeonato)))
            lista.append(("Adicionar equipe a um grupo", lambda: adicionar_equipe_grupo(sistema, campeonato)))
        lista.append(("Listar grupos", campeonato.listar_grupos))
        return lista

    _rodar_menu("GRUPOS", opcoes)


def submenu_partidas(sistema, campeonato):
    def opcoes():
        lista = []
        if _nao_iniciado(campeonato) and not _formato_direto(campeonato):
            lista.append(("Criar partida da fase regular", lambda: criar_partida(sistema, campeonato)))
        lista.append(("Listar partidas", campeonato.listar_partidas))
        if _em_andamento(campeonato) and not _formato_direto(campeonato):
            lista.append(("Registrar resultado da fase regular", lambda: registrar_resultado(sistema, campeonato)))
        return lista

    _rodar_menu("PARTIDAS E RESULTADOS", opcoes)


def submenu_mata_mata(sistema, campeonato):
    def opcoes():
        lista = []
        if _em_andamento(campeonato):
            if campeonato.mata_mata is None:
                lista.append(("Iniciar mata-mata", lambda: iniciar_mata_mata_menu(sistema, campeonato)))
            else:
                lista.append(("Registrar resultado de um confronto", lambda: registrar_resultado_mata_mata(sistema, campeonato)))
                lista.append(("Avançar fase", lambda: avancar_fase_menu(sistema, campeonato)))
        return lista

    _rodar_menu("MATA-MATA", opcoes)


def menu_campeonato(sistema, campeonato):
    def opcoes():
        lista = [("Equipes e jogadores", lambda: submenu_equipes(sistema, campeonato))]

        if _formato_usa_grupos(campeonato):
            lista.append(("Grupos", lambda: submenu_grupos(sistema, campeonato)))

        if not _formato_direto(campeonato):
            lista.append(("Partidas e resultados", lambda: submenu_partidas(sistema, campeonato)))
            lista.append(("Mostrar classificação", lambda: sistema.mostrar_classificacao(campeonato)))

        if _formato_tem_mata_mata(campeonato) and _em_andamento(campeonato):
            lista.append(("Mata-mata", lambda: submenu_mata_mata(sistema, campeonato)))

        lista.append(("Formato e próximo passo", lambda: mostrar_formato(campeonato)))

        if _nao_iniciado(campeonato):
            lista.append(("Iniciar campeonato", lambda: (sistema.iniciar_campeonato(campeonato), print("Campeonato iniciado!"))))
        elif _em_andamento(campeonato):
            lista.append(("Encerrar campeonato", lambda: (sistema.encerrar_campeonato(campeonato), print("Campeonato encerrado."))))

        return lista

    def cabecalho():
        return f"{campeonato}\nPróximo passo: {proximo_passo(campeonato)}\n"

    _rodar_menu("GERENCIAR CAMPEONATO", opcoes, cabecalho)


def acessar_campeonato(sistema):
    campeonatos = sistema.campeonatos
    if not campeonatos:
        print("Nenhum campeonato cadastrado.")
        return

    sistema.listar_campeonatos()
    escolha = ler_opcao(
        "Selecione o campeonato (0 para voltar): ", 0, len(campeonatos)
    )
    if escolha != 0:
        menu_campeonato(sistema, campeonatos[escolha - 1])


def menu_principal():
    sistema = SistemaCampeonatos()

    while True:
        print("\n========== SISTEMA DE CAMPEONATOS ==========")
        print("1 - Criar campeonato")
        print("2 - Listar campeonatos")
        print("3 - Acessar campeonato")
        print("0 - Sair")

        opcao = ler_opcao("Escolha: ", 0, 3)

        if opcao == 1:
            criar_campeonato(sistema)
        elif opcao == 2:
            sistema.listar_campeonatos()
        elif opcao == 3:
            acessar_campeonato(sistema)
        elif opcao == 0:
            print("Encerrando o sistema...")
            break


if __name__ == "__main__":
    menu_principal()