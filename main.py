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

print("===== TESTE COMPLETO DO MATA-MATA =====")

a = EquipeFutebol("Grêmio")
b = EquipeFutebol("Palmeiras")
c = EquipeFutebol("Flamengo")

campeonato = Campeonato("Copa Teste", "Futebol", "Mata-mata")

campeonato.adicionar_equipe(a)
campeonato.adicionar_equipe(b)
campeonato.adicionar_equipe(c)

partida1 = PartidaFutebol(a, b)

campeonato.adicionar_partida(partida1)

classificacao = campeonato.criar_classificacao()
campeonato.iniciar_campeonato()

classificacao.iniciar_mata_mata()

print("\n--- CONFRONTO INICIAL ---")

for confronto in classificacao.confrontos[0]:
    print(confronto["equipe1"].nome, "x", confronto["equipe2"].nome)

print("\n--- TESTE DE REINICIALIZAÇÃO ---")

try:
    classificacao.iniciar_mata_mata()
except ValueError as erro:
    print("Erro esperado:", erro)

print("\n--- RESULTADO DA PRIMEIRA PARTIDA ---")

partida1.registrar_resultado(2, 1)

vencedor = classificacao.registrar_vencedor(partida1)

print("Vencedor:", vencedor.nome)

print("\n--- TESTE DE CONFRONTO INVÁLIDO ---")

partida_invalida = PartidaFutebol(a, c)
partida_invalida.registrar_resultado(1, 0)

try:
    classificacao.registrar_vencedor(partida_invalida)
except ValueError as erro:
    print("Erro esperado:", erro)

print("\n--- AVANÇO PARA A FINAL ---")

classificacao.avancar_fase()

for confronto in classificacao.confrontos[1]:
    print(confronto["equipe1"].nome, "x", confronto["equipe2"].nome)

print("\n--- FINAL ---")

final = PartidaFutebol(a, c)
final.registrar_resultado(3, 1)

classificacao.registrar_vencedor(final)
classificacao.avancar_fase()

print("Campeão:", classificacao.campeao.nome)
print("Finalizado:", classificacao.finalizado)

print("\n--- TESTE DE ENCERRAMENTO ---")

try:
    classificacao.avancar_fase()
except ValueError as erro:
    print("Erro esperado:", erro)

print("\n--- TESTE DE REGISTRO APÓS FINALIZAÇÃO ---")

try:
    classificacao.registrar_vencedor(final)
except ValueError as erro:
    print("Erro esperado:", erro)

print("\n===== FIM DOS TESTES =====")

# def testar_futebol():

#     print("\n========== FASE DE GRUPOS - FUTEBOL ==========")

#     campeonato = Campeonato("Copa do Brasil", "Futebol", "Fase de Grupos")

#     gremio = EquipeFutebol("Grêmio")
#     flamengo = EquipeFutebol("Flamengo")
#     santos = EquipeFutebol("Santos")
#     bahia = EquipeFutebol("Bahia")

#     palmeiras = EquipeFutebol("Palmeiras")
#     internacional = EquipeFutebol("Internacional")
#     corinthians = EquipeFutebol("Corinthians")
#     sao_paulo = EquipeFutebol("São Paulo")

#     campeonato.adicionar_equipe(gremio)
#     campeonato.adicionar_equipe(flamengo)
#     campeonato.adicionar_equipe(santos)
#     campeonato.adicionar_equipe(bahia)

#     campeonato.adicionar_equipe(palmeiras)
#     campeonato.adicionar_equipe(internacional)
#     campeonato.adicionar_equipe(corinthians)
#     campeonato.adicionar_equipe(sao_paulo)

#     campeonato.criar_grupo("Grupo A")
#     campeonato.criar_grupo("Grupo B")

#     campeonato.adicionar_equipe_grupo("Grupo A", gremio)
#     campeonato.adicionar_equipe_grupo("Grupo A", flamengo)
#     campeonato.adicionar_equipe_grupo("Grupo A", santos)
#     campeonato.adicionar_equipe_grupo("Grupo A", bahia)

#     campeonato.adicionar_equipe_grupo("Grupo B", palmeiras)
#     campeonato.adicionar_equipe_grupo("Grupo B", internacional)
#     campeonato.adicionar_equipe_grupo("Grupo B", corinthians)
#     campeonato.adicionar_equipe_grupo("Grupo B", sao_paulo)

#     partida1 = PartidaFutebol(gremio, flamengo)
#     partida2 = PartidaFutebol(santos, bahia)
#     partida3 = PartidaFutebol(gremio, santos)
#     partida4 = PartidaFutebol(flamengo, bahia)
#     partida5 = PartidaFutebol(palmeiras, internacional)
#     partida6 = PartidaFutebol(corinthians, sao_paulo)
#     partida7 = PartidaFutebol(palmeiras, corinthians)
#     partida8 = PartidaFutebol(internacional, sao_paulo)

#     campeonato.adicionar_partida(partida1)
#     campeonato.adicionar_partida(partida2)
#     campeonato.adicionar_partida(partida3)
#     campeonato.adicionar_partida(partida4)
#     campeonato.adicionar_partida(partida5)
#     campeonato.adicionar_partida(partida6)
#     campeonato.adicionar_partida(partida7)
#     campeonato.adicionar_partida(partida8)

#     partida1.registrar_resultado(2, 1)
#     partida2.registrar_resultado(1, 1)
#     partida3.registrar_resultado(3, 0)
#     partida4.registrar_resultado(2, 0)

#     partida5.registrar_resultado(2, 0)
#     partida6.registrar_resultado(1, 2)
#     partida7.registrar_resultado(3, 1)
#     partida8.registrar_resultado(2, 0)

#     classificacao = ClassificacaoFaseGrupos(campeonato, 2)

#     classificacao.mostrar_classificacao()

#     print("\nEQUIPES CLASSIFICADAS:")

#     for nome_grupo in classificacao.classificados:
#         print(nome_grupo)

#         for equipe in classificacao.classificados[nome_grupo]:
#             print(equipe.nome)


# def testar_basquete():

#     print("\n========== FASE DE GRUPOS - BASQUETE ==========")

#     campeonato = Campeonato("Torneio de Basquete", "Basquete", "Fase de Grupos")

#     lakers = EquipeBasquete("Lakers")
#     bulls = EquipeBasquete("Bulls")
#     celtics = EquipeBasquete("Celtics")
#     warriors = EquipeBasquete("Warriors")

#     heat = EquipeBasquete("Heat")
#     suns = EquipeBasquete("Suns")
#     bucks = EquipeBasquete("Bucks")
#     nuggets = EquipeBasquete("Nuggets")

#     campeonato.adicionar_equipe(lakers)
#     campeonato.adicionar_equipe(bulls)
#     campeonato.adicionar_equipe(celtics)
#     campeonato.adicionar_equipe(warriors)

#     campeonato.adicionar_equipe(heat)
#     campeonato.adicionar_equipe(suns)
#     campeonato.adicionar_equipe(bucks)
#     campeonato.adicionar_equipe(nuggets)

#     campeonato.criar_grupo("Grupo A")
#     campeonato.criar_grupo("Grupo B")

#     campeonato.adicionar_equipe_grupo("Grupo A", lakers)
#     campeonato.adicionar_equipe_grupo("Grupo A", bulls)
#     campeonato.adicionar_equipe_grupo("Grupo A", celtics)
#     campeonato.adicionar_equipe_grupo("Grupo A", warriors)

#     campeonato.adicionar_equipe_grupo("Grupo B", heat)
#     campeonato.adicionar_equipe_grupo("Grupo B", suns)
#     campeonato.adicionar_equipe_grupo("Grupo B", bucks)
#     campeonato.adicionar_equipe_grupo("Grupo B", nuggets)

#     partida1 = PartidaBasquete(lakers, bulls)
#     partida2 = PartidaBasquete(celtics, warriors)
#     partida3 = PartidaBasquete(lakers, celtics)
#     partida4 = PartidaBasquete(bulls, warriors)

#     partida5 = PartidaBasquete(heat, suns)
#     partida6 = PartidaBasquete(bucks, nuggets)
#     partida7 = PartidaBasquete(heat, bucks)
#     partida8 = PartidaBasquete(suns, nuggets)

#     campeonato.adicionar_partida(partida1)
#     campeonato.adicionar_partida(partida2)
#     campeonato.adicionar_partida(partida3)
#     campeonato.adicionar_partida(partida4)
#     campeonato.adicionar_partida(partida5)
#     campeonato.adicionar_partida(partida6)
#     campeonato.adicionar_partida(partida7)
#     campeonato.adicionar_partida(partida8)

#     partida1.registrar_resultado(112, 105)
#     partida2.registrar_resultado(98, 110)
#     partida3.registrar_resultado(120, 115)
#     partida4.registrar_resultado(101, 95)

#     partida5.registrar_resultado(110, 100)
#     partida6.registrar_resultado(105, 99)
#     partida7.registrar_resultado(108, 112)
#     partida8.registrar_resultado(115, 100)

#     classificacao = ClassificacaoFaseGrupos(campeonato, 2)

#     classificacao.mostrar_classificacao()

#     print("\nEQUIPES CLASSIFICADAS:")

#     for nome_grupo in classificacao.classificados:
#         print(nome_grupo)
         
#         for equipe in classificacao.classificados[nome_grupo]:
#             print(equipe.nome)


# def main():
#     testar_futebol()
#     testar_basquete()


# if __name__ == "__main__":
#     main()

# def testar_grupos():
#     campeonato = Campeonato("Copa do Brasil", "Futebol", "Fase de Grupos")

#     gremio = EquipeFutebol("Grêmio")
#     flamengo = EquipeFutebol("Flamengo")
#     palmeiras = EquipeFutebol("Palmeiras")
#     internacional = EquipeFutebol("Internacional")

#     campeonato.adicionar_equipe(gremio)
#     campeonato.adicionar_equipe(flamengo)
#     campeonato.adicionar_equipe(palmeiras)
#     campeonato.adicionar_equipe(internacional)

#     campeonato.criar_grupo("Grupo A")
#     campeonato.criar_grupo("Grupo B")

#     campeonato.adicionar_equipe_grupo("Grupo A", gremio)
#     campeonato.adicionar_equipe_grupo("Grupo A", flamengo)

#     campeonato.adicionar_equipe_grupo("Grupo B", palmeiras)
#     campeonato.adicionar_equipe_grupo("Grupo B", internacional)

#     campeonato.listar_grupos()


# def main():
#     testar_grupos()


# if __name__ == "__main__":
#     main()
# def testar_futebol():

#     print("\n========== TESTE CAMPEONATO DE FUTEBOL ==========")

#     campeonato = Campeonato("Brasileirão", "Futebol", "Pontos Corridos")

#     gremio = EquipeFutebol("Grêmio")
#     internacional = EquipeFutebol("Internacional")
#     flamengo = EquipeFutebol("Flamengo")
#     palmeiras = EquipeFutebol("Palmeiras")

#     campeonato.adicionar_equipe(gremio)
#     campeonato.adicionar_equipe(internacional)
#     campeonato.adicionar_equipe(flamengo)
#     campeonato.adicionar_equipe(palmeiras)

#     partida1 = PartidaFutebol(gremio, internacional)
#     partida2 = PartidaFutebol(flamengo, palmeiras)
#     partida3 = PartidaFutebol(gremio, flamengo)
#     partida4 = PartidaFutebol(internacional, palmeiras)

#     campeonato.adicionar_partida(partida1)
#     campeonato.adicionar_partida(partida2)
#     campeonato.adicionar_partida(partida3)
#     campeonato.adicionar_partida(partida4)

#     partida1.registrar_resultado(3, 1)
#     partida2.registrar_resultado(2, 2)
#     partida3.registrar_resultado(1, 2)
#     partida4.registrar_resultado(0, 1)

#     classificacao = ClassificacaoFutebol(campeonato)

#     classificacao.mostrar_classificacao()


# def testar_basquete():

#     print("\n========== TESTE CAMPEONATO DE BASQUETE ==========")

#     campeonato = Campeonato("NBA", "Basquete", "Temporada Regular")

#     lakers = EquipeBasquete("Los Angeles Lakers")
#     bulls = EquipeBasquete("Chicago Bulls")
#     celtics = EquipeBasquete("Boston Celtics")
#     warriors = EquipeBasquete("Golden State Warriors")

#     campeonato.adicionar_equipe(lakers)
#     campeonato.adicionar_equipe(bulls)
#     campeonato.adicionar_equipe(celtics)
#     campeonato.adicionar_equipe(warriors)

#     partida1 = PartidaBasquete(lakers, bulls)
#     partida2 = PartidaBasquete(celtics, warriors)
#     partida3 = PartidaBasquete(lakers, celtics)
#     partida4 = PartidaBasquete(bulls, warriors)

#     campeonato.adicionar_partida(partida1)
#     campeonato.adicionar_partida(partida2)
#     campeonato.adicionar_partida(partida3)
#     campeonato.adicionar_partida(partida4)

#     partida1.registrar_resultado(112, 105)
#     partida2.registrar_resultado(98, 110)
#     partida3.registrar_resultado(120, 115)
#     partida4.registrar_resultado(101, 95)

#     classificacao = ClassificacaoBasquete(campeonato)

#     classificacao.mostrar_classificacao()


# def main():
#     testar_futebol()
#     testar_basquete()


# if __name__ == "__main__":
#     main()
    
# def main():
#     gremio = EquipeFutebol("Grêmio")
#     inter = EquipeFutebol("Internacional")

#     campeonato = Campeonato("Brasileirão", "Futebol", "Pontos Corridos")

#     print("===== CADASTRANDO EQUIPES =====")

#     campeonato.adicionar_equipe(gremio)
#     campeonato.adicionar_equipe(inter)

#     campeonato.listar_equipes()

#     print("\n===== CADASTRANDO PARTIDA =====")

#     partida = PartidaFutebol(gremio, inter)
#     campeonato.adicionar_partida(partida)

#     campeonato.listar_partidas()

#     print("\n===== INICIANDO CAMPEONATO =====")

#     campeonato.iniciar_campeonato()
#     print("Status:", campeonato.status)

#     print("\n===== REGISTRANDO RESULTADO =====")

#     partida.registrar_resultado(3, 1)
#     print(partida)
#     print("Vencedor:", partida.vencedor().nome)

#     print("\n===== ENCERRANDO CAMPEONATO =====")

#     campeonato.encerrar_campeonato()
#     print("Status:", campeonato.status)


# if __name__ == "__main__":
#     main()

# def main():
#     print("===== TESTE ESTATÍSTICAS DE PARTIDA =====")

#     gremio = EquipeFutebol("Grêmio")
#     inter = EquipeFutebol("Internacional")

#     partida = PartidaFutebol(gremio, inter)
#     partida.registrar_resultado(3, 1)

#     estatisticas_gremio = EstatisticasEquipeFutebol(
#         gremio, 3, 58, 14, 12, 2, 0
#     )

#     estatisticas_inter = EstatisticasEquipeFutebol(
#         inter, 1, 42, 8, 16, 3, 1
#     )

#     print("\n", partida)

#     print("\n--- ESTATÍSTICAS DO GRÊMIO ---")
#     print(estatisticas_gremio.mostrar_estatisticas())

#     print("\n--- ESTATÍSTICAS DO INTERNACIONAL ---")
#     print(estatisticas_inter.mostrar_estatisticas())


# if __name__ == "__main__":
#     main()

# def main():

#     print("===== TESTE PARTIDA FUTEBOL =====")

#     gremio = EquipeFutebol("Grêmio")
#     inter = EquipeFutebol("Internacional")

#     partida_futebol = PartidaFutebol(gremio, inter)

#     partida_futebol.registrar_resultado(2, 2)

#     print(partida_futebol)

#     print("Vencedor:", partida_futebol.vencedor())
#     print("Perdedor:", partida_futebol.perdedor())


#     print("\n===== TESTE PARTIDA BASQUETE =====")

#     lakers = EquipeBasquete("Los Angeles Lakers")
#     bulls = EquipeBasquete("Chicago Bulls")

#     partida_basquete = PartidaBasquete(lakers, bulls)

#     try:
#         partida_basquete.registrar_resultado(100, 100)
#     except ValueError as erro:
#         print("Erro:", erro)

#     partida_basquete.registrar_resultado(112, 108)

#     print(partida_basquete)

#     print("Vencedor:", partida_basquete.vencedor().nome)
#     print("Perdedor:", partida_basquete.perdedor().nome)


# if __name__ == "__main__":
#     main()

# def main():
#     equipe1 = EquipeFutebol("Grêmio")
#     equipe2 = EquipeFutebol("Internacional")

#     jogador1 = JogadorFutebol("Suárez", 9, "Atacante", "Direito", 80)
#     jogador2 = JogadorFutebol("Alan Patrick", 10, "Meio-campo", "Direito", 72)

#     equipe1.adicionar_jogador(jogador1)
#     equipe2.adicionar_jogador(jogador2)

#     partida = Partida(equipe1, equipe2)

#     print("=== PARTIDA ===")
#     print(partida)

#     print("\n=== REGISTRANDO RESULTADO ===")
#     partida.registrar_resultado(3, 1)

#     print(partida)

#     print("\n=== RESULTADO FINAL ===")
#     vencedor = partida.vencedor()
#     perdedor = partida.perdedor()

#     print(f"Vencedor: {vencedor.nome}")
#     print(f"Perdedor: {perdedor.nome}")

#     print("\n=== TESTANDO EMPATE ===")
#     partida.registrar_resultado(2, 2)

#     print(partida)

#     vencedor = partida.vencedor()
#     perdedor = partida.perdedor()

#     print(f"Vencedor: {vencedor.nome if vencedor else 'Nenhum'}")
#     print(f"Perdedor: {perdedor.nome if perdedor else 'Nenhum'}")


# if __name__ == "__main__":
#     main()

# def main():
#     partida = Partida(equipe1, equipe2)

#     print(partida)

#     partida.registrar_resultado(3, 1)

#     print(partida)

#     vencedor = vencedor()
#     perdedor = perdedor()
    
#     equipe = EquipeFutebol("Grêmio")
#     equipe2 = EquipeBasquete("Desunião")

#     jogador1 = JogadorFutebol("Suárez", 9, "Atacante", 80, "Direito")
#     jogador2 = JogadorBasquete("LeBron James", 23, "Ala", 2.06, 113)

#     print("Teste 1 - Adicionando jogadores:")
#     equipe.adicionar_jogador(jogador1)
#     equipe.listar_jogadores()
#     equipe2.adicionar_jogador(jogador2)

#     print("Teste 2 - Tentando adicionar jogador de basquete:")
#     try:
#         equipe.adicionar_jogador(jogador2)
#     except TypeError as erro:
#         print(f"Erro capturado: {erro}")

#     print(equipe)
#     print(equipe2)

# if __name__ == "__main__":
#     main()

# class SistemaDeCampeonatos:

#     def __init__(self):
#         self.campeonatos = []

#     def menu_principal(self):
#         while True:
#             print("\nGERENCIADOR DE CAMPEONATOS")
#             print("1 - Criar campeonato")
#             print("2 - Listar campeonatos")
#             print("3 - Gerenciar campeonatos")
#             print("4 - Sair")

#             opcao = input("\nEscolha uma opção: ")

#             if opcao == "1":
#                 print("\nCriar campeonato")

#             elif opcao == "2":
#                 print("\nListar campeonatos")

#             elif opcao == "3":
#                 print("\nGerenciar campeonatos")

#             elif opcao == "4":
#                 print("\nEncerrando...")
#                 break

#             else:
#                 print("\nOpção inválida!")


# def main():
#     sistema = SistemaDeCampeonatos()
#     sistema.menu_principal()


# if __name__ == "__main__":
#     main()
