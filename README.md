<h1 align="center">Trabalho Final TOO</h1>

# Descrição
Trabalho final para disciplina de Tecnologia orientada ao objeto, o objetivo do trabalho é aplicar os conhecimentos adquiridos ao longo do semestre em um projeto de tema único, nesse caso, optei por fazer um sistema para criar e gerenciar campeonatos esportivos, como futebol e basquete; eu jogo alguns campeonatos e vejo que alguns possuem certa dificuldade ao fazer manualmente.

---

# Declaração de uso de IA
Nesse projeto utilizei o chat GPT, modelo GPT-6, da OpenAI para ajudar a desenvolver algumas classes, mas principalemnte para organizar a estrutura do código.

---

<<<<<<< HEAD
# Explicação e dificuldades encontradas
=======
# Dificuldades encontradas
Durante o projeto encontrei algumas dificuldades, como a quantidade de classes aumentando cada vez que o código fica mais específico, deixando o código difícil de entender, a ponto de repetir o nome de uma classe e perceber após certo tempo; além disso, outra dificuldade encontrada era lembrar de  conceitos importantes sobre o tema que era relevante adicionar ao projeto, o que fazia com que tivesse que mudar coisas que eu já havia definido.

---

# Conhecimento adquirido durante o projeto
Durante o projeto precisei relembrar os conceitos vistos ao longo do semestre para colocá-los em prática; o conceito de herança, ele não era algo desafiador, mas nesse projeto acabou sendo muito utilizado e precisei entender bem a ideia; A estrutura do código, como esse foi o meu primeiro projeto em programação orientada ao objeto, era fácil de se perder em meio a tantas classes e arquivos, mas com o tempo foi ficando legal de ver, acabou melhorando e muito minhas práticas com git.

---

# Classes
Classe | Responsabilidade

Campeonato	| Gerencia o campeonato, equipes, partidas, grupos e fases.
Equipe | Representa uma equipe esportiva.
EquipeFutebol | Especialização de equipe de futebol.
EquipeBasquete | Especialização de equipe de basquete.
Jogador | Representa um jogador.
JogadorFutebol | Representa um jogador de futebol.
JogadorBasquete	| Representa um jogador de basquete.
Partida	Representa | uma partida esportiva.
PartidaFutebol	| Implementa as regras de uma partida de futebol.
PartidaBasquete	| Implementa as regras de uma partida de basquete.
FabricaPartida	| Cria partidas conforme a modalidade.
Classificacao	| Define a estrutura básica das classificações.
ClassificacaoBasquete |	Calcula a classificação do basquete.
ClassificacaoPontosCorridos	| Calcula a classificação por pontos corridos.
ClassificacaoFaseGrupos | Gerencia a classificação e os classificados dos grupos.
ClassificacaoMataMata | Gerencia confrontos eliminatórios e definição do campeão.

Acabei deixando todas as classes criadas dentro de model/, mas depois que finalizei elas percebi como seria melhor ter separado elas para ficar mais fácil de identificar.
---

# Pilares
Abstração: Classe classificação com ABC, os métodos são abstratos.
Encapsulamento: Controle de atributos protegidos.
Herança: Basicamente todas as classes herdam de uma classe mãe, por exemplo, existem 5 tipos de classificação diferentes e todos herdam algo da classe Classificação.
Polimorfismo: Classes diferentes sobrepõem o método da outra, um método que isso acontece é o atualizar_tabela()

---

# Padrões de projetos
Factory: FabricaPartida.py para criar partidas de acordo com o esporte do campeonato.
Facade: SistemaCampeonatos.py é a fachada, funciona como porta de entrada para utilizar o sistema.

---

# Instruções
Baixar pyhton 3;
Baixar o arquivo;
Testes de funcionamento;
>>>>>>> Versão1
