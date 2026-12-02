from model.jogador import Jogador

class Equipe:
    def __init__(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome da equipe não pode ser vazio.")

        self._nome = nome
        self._jogadores = []

    @property
    def nome(self):
        return self._nome

    @property
    def jogadores(self):
        return self._jogadores.copy()

    def adicionar_jogador(self, jogador):
        if not isinstance(jogador, Jogador):
            raise TypeError("O objeto precisa ser um jogador válido.")

        if jogador in self._jogadores:
            raise ValueError("Este jogador já está cadastrado na equipe.")

        for cadastrado in self._jogadores:
            if cadastrado.numero == jogador.numero:
                raise ValueError("Já existe um jogador com esse número na equipe.")

        self._jogadores.append(jogador)

    def remover_jogador(self, jogador):
        if jogador not in self._jogadores:
            return False

        self._jogadores.remove(jogador)
        return True

    def listar_jogadores(self):
        if not self._jogadores:
            print("Nenhum jogador cadastrado.")
            return

        for jogador in self._jogadores:
            print(jogador)

    def __str__(self):
        resultado = f"Equipe: {self.nome}\n"

        if not self._jogadores:
            resultado += "Nenhum jogador cadastrado."
        else:
            for jogador in self._jogadores:
                resultado += f"{jogador}\n"

        return resultado