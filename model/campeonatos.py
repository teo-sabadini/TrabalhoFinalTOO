#Equipe
from model.equipeFutebol import EquipeFutebol
from model.equipeBasquete import EquipeBasquete

#Partida
from model.partidaFutebol import PartidaFutebol
from model.partidaBasquete import PartidaBasquete

#Classificação
from model.classificacaoFutebol import ClassificacaoFutebol
from model.classificacaoBasquete import ClassificacaoBasquete
from model.classificacaoPontosCorridos import ClassificacaoPontosCorridos
from model.classificacaFaseGrupos import ClassificacaoFaseGrupos
from model.classificacaoMataMata import ClassificacaoMataMata

class Campeonato:
    def __init__(self, nome, modalidade, formato, quantidade_classificados=2):
        self._nome = nome
        self._modalidade = modalidade
        self._formato = formato
        self._quantidade_classificados = quantidade_classificados
        self._equipes = []
        self._partidas = []
        self._grupos = {}
        self._status = "Campeonato não iniciado"
        self._classificacao = None
        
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
   
    @property
    def classificacao(self):
        return self._classificacao
    
    @property
    def quantidade_classificados(self):
        return self._quantidade_classificados
   
       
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
                
    def criar_classificacao(self):
        if self._formato == "Mata-mata":
            self._classificacao = ClassificacaoMataMata(self)

        elif self._formato == "Fase de grupos":
            self._classificacao = ClassificacaoFaseGrupos(
                self, self._quantidade_classificados
            )
        elif self._formato == "Fase de grupos + Mata-mata" or self._formato == "Mata-mata + Fase de grupos":
            self._classificacao = ClassificacaoFaseGrupos(
                self, self._quantidade_classificados
            )
        elif self._formato == "Pontos corridos":
            if self._modalidade == "Futebol":
                self._classificacao = ClassificacaoPontosCorridos(self)

            elif self._modalidade == "Basquete":
                self._classificacao = ClassificacaoBasquete(self)

            else:
                raise ValueError("Modalidade inválida.")

        else:
            raise ValueError("Formato de campeonato inválido.")

        return self._classificacao
      
    def iniciar_campeonato(self):
        if self._status != "Campeonato não iniciado":
            raise ValueError("O campeonato já foi iniciado.")

        if not self._equipes:
            raise ValueError("O campeonato precisa ter equipes cadastradas.")

        if not self._partidas:
            raise ValueError("O campeonato precisa ter partidas cadastradas.")
        
        if self._formato == "Fase de grupos" or self._formato == "Fase de grupos + Mata-mata":
            if not self._grupos:
                raise ValueError("O campeonato precisa ter grupos cadastrados.")

        if self._classificacao is None:
            self.criar_classificacao()

        self._status = "Campeonato em andamento" 
                
    def atualizar_classificacao(self):
        if self._classificacao is None:
            raise ValueError("A classificação ainda não foi criada.")

        self._classificacao.atualizar_tabela()
            
    def __str__(self):
        return (
        f"Campeonato: {self.nome}\n"
        f"Modalidade: {self.modalidade}\n"
        f"Formato: {self.formato}\n"
        f"Equipes: {len(self._equipes)}\n"
        f"Partidas: {len(self._partidas)}\n"
        f"Status: {self.status}"
    )