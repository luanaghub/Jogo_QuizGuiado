## ============================================================
## Quiz Game - versão guiada (em dupla)
## ============================================================
## Vocês vão construir um quiz simples, JUNTOS, num arquivo só,
## versionando tudo no GitHub.
##
## O arquivo tem duas partes:
##   PASSO 0  -> como começar (GitHub, pasta, trabalho em dupla)
##   BLOCOS 1-5 -> o código do jogo (comentários são PERGUNTAS
##                 para guiar vocês; pensem e escrevam)
## ============================================================
 
 
## ============================================================
## PASSO 0 — ANTES de escrever qualquer código
## ============================================================
##
## Pergunta que todo mundo faz: "eu crio a pasta no meu PC
## primeiro, ou crio o projeto no GitHub primeiro?"
##   -> Resposta: comece NO GITHUB. Quando são dois, é mais fácil.
##
## ------------------------------------------------------------
## (A) UMA pessoa da dupla cria o repositório no site:
##     1. Entre em github.com e clique no botão verde "New"
##     2. Repository name: quiz   |   marque "Public"
##     3. marque "Add a README file"
##     4. clique em "Create repository"
##
## (B) Essa MESMA pessoa dá acesso ao colega (é isso que deixa
##     o outro ajudar e aprovar coisas no repositório):
##     - dentro do repo: aba "Settings" -> "Collaborators"
##     - clique em "Add people" e convide o usuário do colega
##     - o colega aceita o convite (chega no e-mail dele)
##
## (C) AGORA os DOIS trazem o projeto para o PC (passo igual p/ os dois):
##     - no repo do GitHub, clique no botão verde "Code" e copie o link
##     - no VS Code: Cmd/Ctrl + Shift + P -> digite "Git: Clone"
##     - cole o link, escolha uma pasta e abra
##
##   > Por que GitHub primeiro? Assim os dois clonam o MESMO repo e
##     já ficam conectados. Se um criasse só no PC, o outro ficaria
##     de fora até alguém "subir" o projeto.
## ------------------------------------------------------------
##
## COMO UM AJUDA E APROVA O TRABALHO DO OUTRO
## (a parte que parece mágica, mas é simples)
##
## Regra de ouro: ninguém escreve direto na branch principal (main).
## Cada um trabalha na SUA branch e PEDE para juntar.
##
##     1. Crie sua branch: na barra de baixo do VS Code, clique no
##        nome "main" -> "Create new branch" -> dê um nome (ex: parte-ana)
##     2. Faça sua parte e vá salvando: painel Source Control (🌿)
##        -> escreva a mensagem -> Commit -> "Sync"
##     3. No GitHub, abra um "Pull Request" (Compare & pull request):
##        é o pedido "olha o que eu fiz, podem juntar?"
##     4. O COLEGA abre esse Pull Request e:
##        - clica em "Files changed" para ver o que mudou
##        - clica em "Review changes" -> "Approve" para aprovar
##     5. Aprovado, clique em "Merge pull request" para juntar na main
##
##   > É por aqui que um "libera e aprova" o trabalho do outro: pelo
##     Pull Request, o colega vira revisor antes de o código entrar.
##
## Combinem quem faz o quê: por exemplo, uma pessoa cuida dos blocos
## 1-2-3 e a outra dos blocos 4-5. Cada um na sua branch.
## ============================================================
 
 
 
## ============================================================
## AGORA O JOGO — escrevam o código respondendo as perguntas
## ============================================================
 
 
## ------------------------------------------------------------
## 1) Guardar as perguntas
##
## Pensa comigo: um quiz tem VÁRIAS perguntas, e cada pergunta
## tem partes diferentes (o enunciado, as opções e qual é a certa).
##
##  > Que estrutura do Python guarda vários itens em sequência?
##  > E para juntar as partes de UMA pergunta, cada uma com seu
##    "rótulo" (enunciado, opcoes, correta), o que usaríamos?
##
## Crie abaixo uma lista com 2 ou 3 perguntas para começar.
## (deixei o esqueleto da primeira como pista)
## ------------------------------------------------------------
 
perguntas = [
    # {"enunciado": "Qual é a capital do Brasil?",
    #  "opcoes": ["São Paulo", "Brasília", "Salvador"],
    #  "correta": 1},
]
 
 
## ------------------------------------------------------------
## 2) Mostrar UMA pergunta na tela
##
##  > Como você mostraria o enunciado de uma pergunta?
##  > E como mostrar cada opção com um número na frente
##    (1, 2, 3...) para a pessoa escolher?
##      (pensa: o que um `for` faz com a lista de opções?
##       e como numerar enquanto percorre?)
##  > Depois de mostrar, como capturar o que a pessoa digitou?
##      (qual função lê algo do teclado?)
## ------------------------------------------------------------
 
 
 
 
## ------------------------------------------------------------
## 3) Descobrir se a pessoa acertou
##
##  > A resposta certa está guardada como a POSIÇÃO da opção
##    correta na lista. Se a pessoa digita "1", a que posição
##    isso corresponde? (lembra em que número uma lista começa?)
##  > Como comparar a escolha da pessoa com a resposta certa
##    para saber se acertou?
## ------------------------------------------------------------
 
 
 
 
## ------------------------------------------------------------
## 4) Jogar TODAS as perguntas e somar os pontos
##
##  > Como repetir "mostrar pergunta + conferir resposta" para
##    CADA pergunta da lista? (qual laço percorre a lista toda?)
##  > Onde guardar quantos acertos a pessoa fez ao longo do jogo?
##    (que tal uma variável que começa em 0 e cresce a cada acerto?)
## ------------------------------------------------------------
 
 
 
 
## ------------------------------------------------------------
## 5) Mostrar o resultado final
##
##  > Terminadas as perguntas, como mostrar quantos pontos a
##    pessoa fez, de quantas perguntas no total?
##  > (bônus) Como dar uma mensagem diferente para quem foi muito
##    bem e para quem foi mal? (qual estrutura escolhe entre
##    caminhos diferentes?)
## ------------------------------------------------------------
 
 
 
## ------------------------------------------------------------
## Terminou? Então vocês já têm o coração do jogo no ar, no GitHub,
## feito a quatro mãos! No projeto maior a gente vai:
##   - tirar as perguntas daqui e colocar num CSV (feito por IA)
##   - separar "guardar perguntas" de "rodar o jogo" (banco x motor)
##   - somar um ranking
## ------------------------------------------------------------

#### AS PERGUNTAS:
perguntas = {
    "pergunta1": {
        "enunciado": "Qual é a capital do Brasil?",
        "opcoes": ["São Paulo", "Brasília", "Salvador"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta2": {
        "enunciado": "Qual é o maior planeta do Sistema Solar?",
        "opcoes": ["Saturno", "Netuno", "Júpiter"],
        "correta": 2,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta3": {
        "enunciado": "Quem pintou a Mona Lisa?",
        "opcoes": ["Michelangelo", "Leonardo da Vinci", "Rafael"],
        "correta": 1,
        "categoria": "Arte",
        "dificuldade": "fácil"
    },
    "pergunta4": {
        "enunciado": "Em que ano o Brasil foi descoberto?",
        "opcoes": ["1500", "1492", "1521"],
        "correta": 0,
        "categoria": "História",
        "dificuldade": "fácil"
    },
    "pergunta5": {
        "enunciado": "Qual é o idioma oficial do Brasil?",
        "opcoes": ["Espanhol", "Inglês", "Português"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta6": {
        "enunciado": "Quantos lados tem um hexágono?",
        "opcoes": ["5", "6", "7"],
        "correta": 1,
        "categoria": "Matemática",
        "dificuldade": "fácil"
    },
    "pergunta7": {
        "enunciado": "Qual é o animal mais rápido do mundo?",
        "opcoes": ["Leão", "Guepardo", "Cavalo"],
        "correta": 1,
        "categoria": "Animais",
        "dificuldade": "fácil"
    },
    "pergunta8": {
        "enunciado": "Qual planeta é conhecido como o Planeta Vermelho?",
        "opcoes": ["Vênus", "Marte", "Mercúrio"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta9": {
        "enunciado": "Quantos estados tem o Brasil?",
        "opcoes": ["25", "26", "27"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "médio"
    },
    "pergunta10": {
        "enunciado": "Qual é o rio mais longo do mundo?",
        "opcoes": ["Rio Amazonas", "Rio Nilo", "Rio Mississipi"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "médio"
    },
    "pergunta11": {
        "enunciado": "Qual é o símbolo químico do ouro?",
        "opcoes": ["Go", "Or", "Au"],
        "correta": 2,
        "categoria": "Ciências",
        "dificuldade": "médio"
    },
    "pergunta12": {
        "enunciado": "Quem escreveu 'Dom Quixote'?",
        "opcoes": ["Miguel de Cervantes", "William Shakespeare", "Luís de Camões"],
        "correta": 0,
        "categoria": "Literatura",
        "dificuldade": "médio"
    },
    "pergunta13": {
        "enunciado": "Qual é a menor unidade da matéria?",
        "opcoes": ["Molécula", "Átomo", "Elétron"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "médio"
    },
    "pergunta14": {
        "enunciado": "Em que país fica a Torre Eiffel?",
        "opcoes": ["Itália", "Espanha", "França"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta15": {
        "enunciado": "Qual é o maior oceano do mundo?",
        "opcoes": ["Oceano Atlântico", "Oceano Pacífico", "Oceano Índico"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta16": {
        "enunciado": "Quantos ossos tem o corpo humano adulto?",
        "opcoes": ["206", "215", "198"],
        "correta": 0,
        "categoria": "Ciências",
        "dificuldade": "médio"
    },
    "pergunta17": {
        "enunciado": "Qual é a capital da Argentina?",
        "opcoes": ["Córdoba", "Buenos Aires", "Rosário"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta18": {
        "enunciado": "Quem foi o primeiro presidente do Brasil?",
        "opcoes": ["Getúlio Vargas", "Deodoro da Fonseca", "Floriano Peixoto"],
        "correta": 1,
        "categoria": "História",
        "dificuldade": "médio"
    },
    "pergunta19": {
        "enunciado": "Qual é a fórmula química da água?",
        "opcoes": ["H2O", "CO2", "O2"],
        "correta": 0,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta20": {
        "enunciado": "Qual continente tem maior número de países?",
        "opcoes": ["Ásia", "América", "África"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "difícil"
    },
    "pergunta21": {
        "enunciado": "Qual instrumento tem 88 teclas?",
        "opcoes": ["Órgão", "Piano", "Acordeão"],
        "correta": 1,
        "categoria": "Música",
        "dificuldade": "médio"
    },
    "pergunta22": {
        "enunciado": "Qual é a velocidade da luz no vácuo?",
        "opcoes": ["300.000 km/s", "150.000 km/s", "500.000 km/s"],
        "correta": 0,
        "categoria": "Ciências",
        "dificuldade": "médio"
    },
    "pergunta23": {
        "enunciado": "Em que ano começou a Segunda Guerra Mundial?",
        "opcoes": ["1941", "1939", "1945"],
        "correta": 1,
        "categoria": "História",
        "dificuldade": "médio"
    },
    "pergunta24": {
        "enunciado": "Qual é o país mais populoso do mundo?",
        "opcoes": ["Índia", "China", "Estados Unidos"],
        "correta": 0,
        "categoria": "Geografia",
        "dificuldade": "médio"
    },
    "pergunta25": {
        "enunciado": "Quantos planetas tem o Sistema Solar?",
        "opcoes": ["7", "8", "9"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta26": {
        "enunciado": "Qual é o metal mais abundante na crosta terrestre?",
        "opcoes": ["Ferro", "Alumínio", "Cobre"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "difícil"
    },
    "pergunta27": {
        "enunciado": "Quem desenvolveu a teoria da relatividade?",
        "opcoes": ["Isaac Newton", "Albert Einstein", "Nikola Tesla"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta28": {
        "enunciado": "Qual é a capital do Japão?",
        "opcoes": ["Osaka", "Tóquio", "Quioto"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta29": {
        "enunciado": "Qual escritor brasileiro escreveu 'Memórias Póstumas de Brás Cubas'?",
        "opcoes": ["José de Alencar", "Machado de Assis", "Clarice Lispector"],
        "correta": 1,
        "categoria": "Literatura",
        "dificuldade": "médio"
    },
    "pergunta30": {
        "enunciado": "Quantos continentes existem no mundo?",
        "opcoes": ["5", "6", "7"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta31": {
        "enunciado": "Qual é o elemento mais leve da tabela periódica?",
        "opcoes": ["Hélio", "Hidrogênio", "Lítio"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "médio"
    },
    "pergunta32": {
        "enunciado": "Em que cidade ocorreram os primeiros Jogos Olímpicos modernos?",
        "opcoes": ["Roma", "Paris", "Atenas"],
        "correta": 2,
        "categoria": "Esportes",
        "dificuldade": "médio"
    },
    "pergunta33": {
        "enunciado": "Qual é o maior deserto do mundo?",
        "opcoes": ["Deserto do Saara", "Deserto Antártico", "Deserto de Gobi"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "difícil"
    },
    "pergunta34": {
        "enunciado": "Qual é o nome do processo pelo qual as plantas produzem seu alimento?",
        "opcoes": ["Respiração", "Fotossíntese", "Digestão"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta35": {
        "enunciado": "Quantas cordas tem um violão padrão?",
        "opcoes": ["5", "6", "7"],
        "correta": 1,
        "categoria": "Música",
        "dificuldade": "fácil"
    },
    "pergunta36": {
        "enunciado": "Qual pintor holandês cortou a própria orelha?",
        "opcoes": ["Rembrandt", "Vincent van Gogh", "Johannes Vermeer"],
        "correta": 1,
        "categoria": "Arte",
        "dificuldade": "médio"
    },
    "pergunta37": {
        "enunciado": "Em que ano o homem pisou na Lua pela primeira vez?",
        "opcoes": ["1965", "1969", "1972"],
        "correta": 1,
        "categoria": "História",
        "dificuldade": "fácil"
    },
    "pergunta38": {
        "enunciado": "Qual é a montanha mais alta do mundo?",
        "opcoes": ["K2", "Monte Everest", "Mont Blanc"],
        "correta": 1,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta39": {
        "enunciado": "Qual país tem a maior extensão territorial do mundo?",
        "opcoes": ["Estados Unidos", "China", "Rússia"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "fácil"
    },
    "pergunta40": {
        "enunciado": "Quantos lados tem um triângulo?",
        "opcoes": ["2", "3", "4"],
        "correta": 1,
        "categoria": "Matemática",
        "dificuldade": "fácil"
    },
    "pergunta41": {
        "enunciado": "Qual é o número de jogadores em um time de futebol em campo?",
        "opcoes": ["9", "10", "11"],
        "correta": 2,
        "categoria": "Esportes",
        "dificuldade": "fácil"
    },
    "pergunta42": {
        "enunciado": "Qual é o país de origem do sushi?",
        "opcoes": ["China", "Coreia do Sul", "Japão"],
        "correta": 2,
        "categoria": "Cultura",
        "dificuldade": "fácil"
    },
    "pergunta43": {
        "enunciado": "Qual é o maior mamífero terrestre?",
        "opcoes": ["Rinoceronte", "Hipopótamo", "Elefante africano"],
        "correta": 2,
        "categoria": "Animais",
        "dificuldade": "fácil"
    },
    "pergunta44": {
        "enunciado": "Qual é a capital da Austrália?",
        "opcoes": ["Sydney", "Melbourne", "Camberra"],
        "correta": 2,
        "categoria": "Geografia",
        "dificuldade": "médio"
    },
    "pergunta45": {
        "enunciado": "Quantos cromossomos tem uma célula humana saudável?",
        "opcoes": ["23", "44", "46"],
        "correta": 2,
        "categoria": "Ciências",
        "dificuldade": "difícil"
    },
    "pergunta46": {
        "enunciado": "Qual é o nome do teorema que diz que em um triângulo retângulo, a² + b² = c²?",
        "opcoes": ["Teorema de Tales", "Teorema de Pitágoras", "Teorema de Euclides"],
        "correta": 1,
        "categoria": "Matemática",
        "dificuldade": "médio"
    },
    "pergunta47": {
        "enunciado": "Qual é o país que inventou o carnaval tal como é celebrado no Brasil?",
        "opcoes": ["Portugal", "Itália", "Espanha"],
        "correta": 1,
        "categoria": "Cultura",
        "dificuldade": "difícil"
    },
    "pergunta48": {
        "enunciado": "Qual é o nome do satélite natural da Terra?",
        "opcoes": ["Titã", "Lua", "Fobos"],
        "correta": 1,
        "categoria": "Ciências",
        "dificuldade": "fácil"
    },
    "pergunta49": {
        "enunciado": "Qual escritor escreveu '1984'?",
        "opcoes": ["Aldous Huxley", "George Orwell", "Ray Bradbury"],
        "correta": 1,
        "categoria": "Literatura",
        "dificuldade": "médio"
    },
    "pergunta50": {
        "enunciado": "Qual é o osso mais longo do corpo humano?",
        "opcoes": ["Úmero", "Tíbia", "Fêmur"],
        "correta": 2,
        "categoria": "Ciências",
        "dificuldade": "médio"
    }
}