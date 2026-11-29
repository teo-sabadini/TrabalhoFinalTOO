class Equipe:
    def __init__(self, nome):
        self._nome = nome
        self._jogadores = []
        
    @property
    def nome(self):
        return self._nome
    
    @property
    def jogadores(self):
        return self._jogadores.copy()

    def adicionar_jogador(self, jogador):
        self._jogadores.append(jogador)

    def remover_jogador(self, jogador):
        if jogador in self._jogadores:
            self._jogadores.remove(jogador)
            return True
        return False

    def listar_jogadores(self):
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