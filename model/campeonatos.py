from model.equipeFutebol import EquipeFutebol
from model.equipeBasquete import EquipeBasquete
from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete

class Campeonato:
    def __init__(self, nome, modalidade, formato):
        self._nome = nome
        self._modalidade = modalidade
        self._formato = formato
        self._equipes = []
        self._partidas = []
        self._grupos = {}
        self._status = "Campeonato não iniciado"
        
    @property
    def nome(self):
        return self._nome
    
    @property
    def modalidade(self):
        return self._modalidade
    
    @property
    def formato(self):
        return self._formato
    
    @property
    def equipes(self):
        return self._equipes.copy()

    @property
    def partidas(self):
        return self._partidas.copy()

    @property
    def status(self):
       return self._status
   
    @property
    def grupos(self):
       return self._grupos.copy()
   
       
    def adicionar_equipe(self, equipe):
        if self.modalidade == "Futebol":
            if not isinstance(equipe, EquipeFutebol):
                raise TypeError("Este campeonato aceita somente equipes de futebol.")

        elif self.modalidade == "Basquete":
            if not isinstance(equipe, EquipeBasquete):
                raise TypeError("Este campeonato aceita somente equipes de basquete.")

        else:
            raise ValueError("Modalidade não reconhecida.")

        if equipe in self._equipes:
            raise ValueError("Esta equipe já está cadastrada no campeonato.")

        self._equipes.append(equipe)
        
    def remover_equipe(self, equipe):
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível remover equipes após o início.")

        if equipe not in self._equipes:
            raise ValueError("Equipe não encontrada.")
        
        for partida in self._partidas:
            if equipe == partida.equipe1 or equipe == partida.equipe2:
                raise ValueError("A equipe possui partidas cadastradas.")

        self._equipes.remove(equipe)

    def adicionar_partida(self, partida):
        if self.modalidade == "Futebol":
            if not isinstance(partida, PartidaFutebol):
                raise TypeError("Este campeonato aceita somente partidas de futebol.")
        
        elif self.modalidade == "Basquete":
            if not isinstance(partida, PartidaBasquete):
                raise TypeError("Este campeonato aceita somente partidas de basquete.")
            
        else:
            raise ValueError("Modalidade não encontrada.")
        
        if self._status != "Campeonato não iniciado":
            raise ValueError("Não é possível adicionar partidas após o início.")

        if partida.equipe1 not in self._equipes or partida.equipe2 not in self._equipes:
            raise ValueError("As duas equipes precisam estar cadastradas.")

        if partida in self._partidas:
            raise ValueError("Esta partida já está cadastrada.")

        self._partidas.append(partida)
        
    def iniciar_campeonato(self):
        if self._status != "Campeonato não iniciado":
            raise ValueError("O campeonato já foi iniciado.")

        if len(self._equipes) < 2:
            raise ValueError("O campeonato precisa de pelo menos duas equipes.")

        if not self._partidas:
            raise ValueError("O campeonato precisa ter partidas cadastradas.")

        self._status = "Campeonato em andamento"
        
    def encerrar_campeonato(self):
        if self._status != "Campeonato em andamento":
            raise ValueError("O campeonato não está em andamento.")

        for partida in self._partidas:
            if partida.resultado is None:
                raise ValueError("Ainda existem partidas sem resultado.")

        self._status = "Campeonato encerrado"
        
    def listar_equipes(self):
        if not self._equipes:
            print("Nenhuma equipe cadastrada.")
            return

        for equipe in self._equipes:
            print(equipe.nome)

    def listar_partidas(self):
        if not self._partidas:
            print("Nenhuma partida cadastrada.")
            return

        for partida in self._partidas:
            print(partida)
            
    def criar_grupo(self, nome):
        if nome in self._grupos:
            raise ValueError("Este grupo já existe")
        
        self._grupos[nome] = []
        
    def adicionar_equipe_grupo(self, nome_grupo, equipe):
        if nome_grupo not in self._grupos:
            raise ValueError("Grupo não encontrado.")

        if equipe not in self._equipes:
            raise ValueError("Equipe não cadastrada no campeonato.")

        if equipe in self._grupos[nome_grupo]:
            raise ValueError("Equipe já cadastrada neste grupo.")

        self._grupos[nome_grupo].append(equipe)
        
    def listar_grupos(self):
        for nome_grupo in self._grupos:
            print(nome_grupo)
            print("--------------------")

            for equipe in self._grupos[nome_grupo]:
                print(equipe.nome)
            
    def __str__(self):
        return (
        f"Campeonato: {self.nome}\n"
        f"Modalidade: {self.modalidade}\n"
        f"Formato: {self.formato}\n"
        f"Equipes: {len(self._equipes)}\n"
        f"Partidas: {len(self._partidas)}\n"
        f"Status: {self.status}"
    )