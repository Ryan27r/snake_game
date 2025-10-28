import pygame
import random

# Inicialização
pygame.init()
pygame.display.set_caption('Snake game')
largura, altura = 1200, 720
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

# Cores
preta = (0, 0, 0)
branca = (255, 255, 255)
vermelho = (0,255,0)
verde = (255,28,174)

# Snake
t_quadrado = 22
v_snake = 15

# Funções
def gerar_comida():
    comida_x = round(random.randrange(0, largura - t_quadrado) / t_quadrado) * t_quadrado
    comida_y = round(random.randrange(0, altura - t_quadrado) / t_quadrado) * t_quadrado
    return comida_x,comida_y

def desenhar_comida(tamanho, comida_x, comida_y):pip install pygame

pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho, tamanho])

def desenhar_cobra(tamanho, pixels):
    for pixel in pixels:
        pygame.draw.rect(tela, verde, [pixel[0], pixel[1], tamanho, tamanho])

def desenhar_pontuacao(pontuacao):
    fonte = pygame.font.SysFont('Helvetica', 35)
    texto = fonte.render(f'Pontos: {pontuacao}', True, branca)
    tela.blit(texto, [2, 2])

def selecionar_v(tecla):
    if tecla == pygame.K_DOWN:
        v_x = 0
        v_y = t_quadrado
    elif tecla == pygame.K_UP:
        v_x = 0
        v_y = -t_quadrado
    elif tecla == pygame.K_RIGHT:
        v_x = t_quadrado
        v_y = 0
    elif tecla == pygame.K_LEFT:
        v_x = -t_quadrado
        v_y = 0
    else:
        v_x = 0
        v_y = 0
    return v_x, v_y

def rodar_jogo():
    game_over = False

    # Status iniciais da cobrinha
    x = largura / 2
    y = altura / 2
    v_x = 0
    v_y = 0
    tam_cobra = 1
    pixels = []
    comida_x, comida_y = gerar_comida()

    while not game_over:
        tela.fill(preta)

        # verificação de colisão
        distancia = ((x - comida_x) ** 2 + (y - comida_y) ** 2) ** 0.5
        if distancia <= t_quadrado:
            tam_cobra += 1
            comida_x, comida_y = gerar_comida()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                game_over = True
            elif evento.type == pygame.KEYDOWN:
                nova_v_x, nova_v_y = selecionar_v(evento.key)
                if nova_v_x != 0 or nova_v_y != 0:
                    v_x, v_y = nova_v_x, nova_v_y

        desenhar_comida(t_quadrado, comida_x, comida_y)

        # Atualização da posição da cobra
        x += v_x
        y += v_y

        # colisão com as bordas:
        if x >= largura or x < 0 or y >= altura or y < 0:
            game_over = True

        pixels.append([x, y])

        if len(pixels) > tam_cobra:
            del pixels[0]

        for pixel in pixels[:-1]:
            if pixel == [x, y]:
                game_over = True

        desenhar_cobra(t_quadrado, pixels)
        desenhar_pontuacao(tam_cobra - 1)

        # Criar uma nova comida
        if x == comida_x and y == comida_y:
            tam_cobra += 1
            comida_x, comida_y = gerar_comida()

        # Atualização da tela
        pygame.display.update()
        relogio.tick(v_snake)

# Executar o jogo
rodar_jogo()
pygame.quit()