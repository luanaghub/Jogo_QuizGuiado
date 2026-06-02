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
 
perguntas = {pergunta1 = {
     "enunciado": "Qual é a capital do Brasil?",
      "opcoes": ["São Paulo", "Brasília", "Salvador"],
      "correta": 1, "categoria": "Geografia", "dificuldade": "fácil"}, 
      pergunta2 = {}
 
 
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
nome = input('Qual seu nome?') #pega uma questão do dicionário e devolver a resposta.
 
 
 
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