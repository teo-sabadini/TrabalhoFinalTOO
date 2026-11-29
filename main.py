from model.jogador import Jogador
from model.jogadorBasquete import JogadorBasquete
from model.jogadorFutebol import JogadorFutebol
from model.equipe import Equipe
from model.equipeBasquete import EquipeBasquete
from model.equipeFutebol import EquipeFutebol
from model.partida import Partida
from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete

def main():

    print("===== TESTE PARTIDA FUTEBOL =====")

    gremio = EquipeFutebol("Grêmio")
    inter = EquipeFutebol("Internacional")

    partida_futebol = PartidaFutebol(gremio, inter)

    partida_futebol.registrar_resultado(2, 2)

    print(partida_futebol)

    print("Vencedor:", partida_futebol.vencedor())
    print("Perdedor:", partida_futebol.perdedor())


    print("\n===== TESTE PARTIDA BASQUETE =====")

    lakers = EquipeBasquete("Los Angeles Lakers")
    bulls = EquipeBasquete("Chicago Bulls")

    partida_basquete = PartidaBasquete(lakers, bulls)

    try:
        partida_basquete.registrar_resultado(100, 100)
    except ValueError as erro:
        print("Erro:", erro)

    partida_basquete.registrar_resultado(112, 108)

    print(partida_basquete)

    print("Vencedor:", partida_basquete.vencedor().nome)
    print("Perdedor:", partida_basquete.perdedor().nome)


if __name__ == "__main__":
    main()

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
