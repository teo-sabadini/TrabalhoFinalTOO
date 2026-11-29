from model.jogador import Jogador
from model.jogadorBasquete import JogadorBasquete
from model.jogadorFutebol import JogadorFutebol
from model.equipe import Equipe
from model.equipeBasquete import EquipeBasquete
from model.equipeFutebol import EquipeFutebol

def main():
    equipe = EquipeFutebol("Grêmio")
    equipe2 = EquipeBasquete("Desunião")

    jogador1 = JogadorFutebol("Suárez", 9, "Atacante", 80, "Direito")
    jogador2 = JogadorBasquete("LeBron James", 23, "Ala", 2.06, 113)

    print("Teste 1 - Adicionando jogadores:")
    equipe.adicionar_jogador(jogador1)
    equipe.listar_jogadores()
    equipe2.adicionar_jogador(jogador2)

    print("Teste 2 - Tentando adicionar jogador de basquete:")
    try:
        equipe.adicionar_jogador(jogador2)
    except TypeError as erro:
        print(f"Erro capturado: {erro}")

    print("Jogadores cadastrados na equipe:")
    equipe.listar_jogadores()

    print(equipe)
    print(equipe2)

if __name__ == "__main__":
    main()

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
