#pyinstaller --noconsole --onefile --add-data "fotos;fotos" seu_jogo.py

import pygame
import sys
import random


pygame.init()
WIDTH, HEIGHT = 600, 400
WIN = pygame.display.set_mode((WIDTH, HEIGHT)) #set window size
pygame.display.set_caption("Ping Pong") # set title

# Colors and Fonts
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
BLUE = (135, 206, 235)
YELLOW = (255, 255, 0)
FONT = pygame.font.SysFont("arial", 32)
FONT_small = pygame.font.SysFont("arial", 20)

tema_sup = FONT.render("Você Perdeu", True, BLACK)
jogar_dnv_sup = FONT.render("CLIQUE PARA JOGAR", True, BLACK, GREEN)

# c) Obter a Posição (Retângulo)
# Isso facilita centralizar ou posicionar o texto.
tema_rect = tema_sup.get_rect(center=(WIDTH // 2, HEIGHT // 3))
jogar_dnv_rect = jogar_dnv_sup.get_rect(center=(WIDTH // 2, HEIGHT*3 // 4))

# Objects
width_bar = 50
height_bar = 5
x_bar_home = WIDTH / 2 - width_bar/2
x_bar = x_bar_home
y_bar_home = HEIGHT - 20
y_bar = y_bar_home
vxbar_init = 8
vxbar = vxbar_init

# Propriedades do Círculo
radius = 10
xc_home = WIDTH // 2
yc_home = HEIGHT // 2
xc = xc_home
yc = yc_home

vxc_init = 0
vyc_init = 5
vxc = vxc_init # velocity x circle
vyc = vyc_init # velocity y circle
circle_center = (xc,yc)
circle_hitbox = pygame.Rect(xc - radius, yc - radius, 2*radius, 2*radius)

# Variables
score = 0
high_score = 0

clock = pygame.time.Clock() # gerar o FPS
game_active = True
running = True
# Main loop
while running:
    
    if game_active:
        WIN.fill(BLACK)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            vxbar = -vxbar_init
        if keys[pygame.K_RIGHT]:
            vxbar = vxbar_init
        x_bar += vxbar
        bar = pygame.Rect(x_bar, y_bar, width_bar, height_bar)
        pygame.draw.rect(WIN, WHITE, bar)
        circle_hitbox = pygame.Rect(xc - radius, yc - radius, 2*radius, 2*radius)
        pygame.draw.circle(WIN, WHITE, (xc, yc), radius)
        xc += vxc
        yc += vyc
        if x_bar + width_bar > WIDTH:
            x_bar = WIDTH - width_bar
        if x_bar < 0:
            x_bar = 0
        if circle_hitbox.colliderect(bar):
            vyc = -vyc
            yc = y_bar - radius
            vxc = vxbar / 2
            if vxbar == 0:
                vxc = random.randint(-10 , 10)
        if xc + radius > WIDTH:
            vxc = -vxc
            
        if xc - radius < 0:
            vxc = -vxc
        if yc + radius > HEIGHT:
            game_active = False
            if score > high_score:
                    high_score = score
            score = 0
            xc = xc_home
            yc = yc_home
            vxc = vxc_init # velocity x circle
            vyc = vyc_init # velocity y circle
            x_bar = x_bar_home
            y_bar = y_bar_home
        if yc - radius < 0:
            vyc = -vyc
            yc = radius
            score += 1
        if score > 0:
            if vyc > 0:
                vyc = vyc_init + score*0.2
            else:
                vyc = -vyc_init -score*0.2
        vxbar = 0
        score_sup = FONT_small.render(f"Score: {score}", True, WHITE)
        score_rect = score_sup.get_rect(center=(40, 20))
        WIN.blit(score_sup, score_rect)

    if not(game_active):
        WIN.fill(BLUE)
        WIN.blit(tema_sup, tema_rect) # desenha texto_superficie em texto_retangulo
        # Renderização do texto atualizado:
        high_score_sup = FONT.render(f"High Score: {high_score}", True, BLACK)
        # # Obter a posição (exemplo: canto superior esquerdo)
        high_score_rect = high_score_sup.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        # # Desenhar na tela principal (WIN)
        WIN.blit(high_score_sup, high_score_rect)
        WIN.blit(tema_sup, tema_rect)
        WIN.blit(jogar_dnv_sup, jogar_dnv_rect)
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not(game_active):
                game_active = True
                

    pygame.display.update()
    clock.tick(60)
    pygame.display.flip()

pygame.quit()
sys.exit()