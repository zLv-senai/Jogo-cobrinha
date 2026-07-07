import pygame     #Importa a biblioteca Pygame.
import random       #Importa a biblioteca random.Será usada para gerar posições aleatórias da comida.
import time         #Importa a biblioteca time.Será usada para controlar o tempo de execução do jogo.
import os           #Importa a biblioteca os.Será usada para manipular arquivos e diretórios.

# localização das pastas do jogo
game_folder = os.path.dirname(__file__)  #Obtém o diretório do arquivo atual.
sons_folder = os.path.join(game_folder, "sons")  #Cria o caminho para

# Inicialização
pygame.init()                   #inicia o pygame
pygame.mixer.init()             #inicia o mixer do pygame para sons



# Configurações da tela
LARGURA = 600       #Define a largura da janela em 600 pixels.
ALTURA = 400        #Define a altura da janela em 400 pixels.
TELA = pygame.display.set_mode((LARGURA, ALTURA))   #Cria a janela do jogo.Utiliza os valores de largura e altura definidos anteriormente.
pygame.display.set_caption("Snake Game") # Define o título da janela.

# Cores Cor preta. RGB: Vermelho=0, Verde=0, Azul=0.
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)

# Tamanho do bloco Cada segmento da cobra e a comida terão 25 pixels de largura e altura.
TAMANHO = 25

# Fonte
fonte = pygame.font.SysFont("Arial", 25)  #Cria uma fonte Arial de tamanho 25.Será usada para exibir mensagens e pontuação.

clock = pygame.time.Clock() #serve para controlar a velocidade do jogo (FPS) e medir o tempo entre quadros.

def tela_menu():
    pygame.mixer.music.load(os.path.join(sons_folder, "musica_menu.mp3"))  # carrega a música de fundo
    pygame.mixer.music.play(-1)  # -1 = toca em loop infinito
    pygame.mixer.music.set_volume(0.5)  # define o volume da música (0.0 a 1.0)
    

    esperando = True
    while esperando:
        TELA.fill(PRETO)

        titulo = fonte.render("SNAKE GAME", True, VERDE)
        instrucao = fonte.render("Pressione ENTER para começar", True, BRANCO)

        # centraliza o texto na tela
        TELA.blit(titulo, [LARGURA // 2 - titulo.get_width() // 2, ALTURA // 2 - 60])
        TELA.blit(instrucao, [LARGURA // 2 - instrucao.get_width() // 2, ALTURA // 2])

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    esperando = False

        clock.tick(15)

    pygame.mixer.music.stop()  # para a música do menu antes do jogo começar

def desenhar_cobra(lista_cobra): #Cria a função responsável por desenhar a cobra.
    for bloco in lista_cobra:  #Percorre todos os segmentos da cobra.
        pygame.draw.rect(TELA, VERDE, [bloco[0], bloco[1], TAMANHO, TAMANHO]) #Desenha um retângulo verde.

def mostrar_pontuacao(pontos): # é uma função criada pelo programador para exibir a pontuação do jogo na tela.
    texto = fonte.render(f"Pontos: {pontos}", True, BRANCO) #Esse trecho serve para criar o texto da pontuação e desenhá-lo na tela.
    TELA.blit(texto, [10, 10]) #Desenha o texto na tela.

def jogo():   #Função que executa todo o jogo.
    x = LARGURA // 2    #Coloca a cobra no centro horizontal.
    y = ALTURA // 2   #Coloca a cobra no centro vertical.

    dx = 0      #Velocidade horizontal.
    dy = 0      #Velocidade vertical.

    cobra = []      #Lista que armazena os segmentos.
    comprimento = 1 #Tamanho inicial da cobra.

    comida_x = random.randrange(0, LARGURA - TAMANHO, TAMANHO) #Gera uma posição horizontal aleatória.
    comida_y = random.randrange(0, ALTURA - TAMANHO, TAMANHO) #Gera uma posição vertical aleatória.

    rodando = True      #Indica se o jogo continua funcionando.
    game_over = False   #Indica se o jogo acabou.

    while rodando:  #Executa continuamente enquanto o jogo estiver ativo.
        while game_over:    #Executa quando o jogador perde
            TELA.fill(PRETO)    #Pinta toda a tela de preto
            msg = fonte.render("Game Over! Pressione C para continuar ou Q para sair", True, VERMELHO)#Cria a mensagem de derrota.
            TELA.blit(msg, [40, ALTURA // 2])
            mostrar_pontuacao(comprimento - 1)
            pygame.display.update()

            for event in pygame.event.get():#Captura eventos do teclado e mouse.
                if event.type == pygame.KEYDOWN: #verifica se uma tecla foi pressionada.
                    if event.key == pygame.K_q: #Se a tecla Q for pressionada, o jogo é encerrado.
                        rodando = False #Indica que o jogo não está mais rodando.
                        game_over = False   #Indica que o jogo não está mais em estado de game over.
                    if event.key == pygame.K_c:#
                        jogo()  #Reinicia o jogo chamando a função jogo() novamente.

        for event in pygame.event.get():    #Captura eventos do teclado e mouse.
            if event.type == pygame.QUIT:   #Verifica se o jogador clicou no botão de fechar a janela.
                rodando = False             #Indica que o jogo não está mais rodando.
            if event.type == pygame.KEYDOWN:#Verifica se uma tecla foi pressionada.
                if event.key == pygame.K_LEFT:  #Se a tecla de seta para a esquerda for pressionada.
                    dx = -TAMANHO               #Define a velocidade horizontal para a esquerda.
                    dy = 0                      #Define a velocidade vertical para 0, garantindo que a cobra se mova apenas horizontalmente.
                elif event.key == pygame.K_RIGHT:   #Se a tecla de seta para a direita for pressionada.
                    dx = TAMANHO            #Define a velocidade horizontal para a direita. 
                    dy = 0                #Define a velocidade vertical para 0, garantindo que a cobra se mova apenas horizontalmente.
                elif event.key == pygame.K_UP:      #Se a tecla de seta para cima for pressionada.
                    dy = -TAMANHO                   #Define a velocidade vertical para cima.
                    dx = 0                          #Define a velocidade horizontal para 0, garantindo que a cobra se mova apenas verticalmente.
                elif event.key == pygame.K_DOWN:    #Se a tecla de seta para baixo for pressionada.
                    dy = TAMANHO                    #Define a velocidade vertical para baixo.
                    dx = 0                          #Define a velocidade horizontal para 0, garantindo que a cobra se mova apenas verticalmente.

        x += dx                     #Atualiza a posição horizontal da cobra com base na velocidade horizontal.
        y += dy                 #Atualiza a posição vertical da cobra com base na velocidade vertical.

        # Colisão com borda
        if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA:  #Verifica se a cobra colidiu com as bordas da tela. Se a posição horizontal ou vertical da cobra estiver fora dos limites da tela, o jogo termina.
            game_over = True        #Indica que o jogo está em estado de game over.

        TELA.fill(PRETO)        #Pinta toda a tela de preto, limpando o quadro anterior antes de desenhar a nova posição da cobra e da comida.

        pygame.draw.rect(TELA, VERMELHO, [comida_x, comida_y, TAMANHO, TAMANHO])        #Desenha a comida na tela como um retângulo vermelho na posição aleatória gerada anteriormente.

        cabeca = []             #Cria uma lista para armazenar as coordenadas da cabeça da cobra.
        cabeca.append(x)        #Adiciona a coordenada horizontal da cabeça da cobra à lista cabeca.
        cabeca.append(y)        #Adiciona a coordenada vertical da cabeça da cobra à lista cabeca.
        cobra.append(cabeca)    #Adiciona a lista cabeca à lista cobra, representando o segmento mais recente da cobra.

        if len(cobra) > comprimento:
            del cobra[0]

        # Colisão com o próprio corpo
        for bloco in cobra[:-1]:
            if bloco == cabeca:
                game_over = True

        desenhar_cobra(cobra)
        mostrar_pontuacao(comprimento - 1)

        pygame.display.update()             #Atualiza a tela do jogo, exibindo a nova posição da cobra, da comida e a pontuação atualizada.

        # Comer comida
        if x == comida_x and y == comida_y:
            
            comida_x = random.randrange(0, LARGURA - TAMANHO, TAMANHO)
            comida_y = random.randrange(0, ALTURA - TAMANHO, TAMANHO)
            comprimento += 1

        clock.tick(10)

    pygame.quit()

# Iniciar o jogo
tela_menu()
jogo()