import pygame
import sys
import random

pygame.init()

# Resolución de la ventana
WIDTH, HEIGHT = 800, 600
pantalla = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Super Mega Mini Mario Bros Turbo")

# Colores
CELESTE = (135, 206, 235)
VERDE = (0, 200, 0)
ROJO = (200, 50, 50)
AMARILLO = (255, 215, 0)
NEGRO = (0, 0, 0)
GRIS = (100, 100, 100)
ROSA = (255, 20, 147)

# Jugador
jugador = pygame.Rect(100, 400, 40, 50)
vel_y = 0
en_el_suelo = False

# Físicas
gravedad = 0.8
salto = -18
vel_mov = 5

# Detectar caída al vacío (después de aplicar gravedad)
if jugador.y > HEIGHT + 100:  # 100 píxeles de margen
    is_game_over = True

# Plataformas
plataformas = [pygame.Rect(0, 570, 1000, 30)]
for i in range(8):
    x = 300 + i * 180
    y = random.randint(300, 500)
    plataformas.append(pygame.Rect(x, y, 100, 20))

# Monedas y enemigos
monedas = []
enemigos = []
obstaculos = []
puntaje = 0
fuente = pygame.font.SysFont("consolas", 30)

# Variables de juego
reloj = pygame.time.Clock()
camara_x = 0
scroll = 0
checkpoint = None
is_game_over = False


# Función para reiniciar el juego
def reiniciar_juego():
    global jugador, vel_y, plataformas, monedas, enemigos, camara_x, puntaje, scroll, checkpoint, is_game_over
    jugador.x, jugador.y = 100, 400
    vel_y = 0
    camara_x = 0
    puntaje = 0
    scroll = 0
    is_game_over = False
    plataformas = [pygame.Rect(0, 570, 1000, 30)]
    monedas.clear()
    enemigos.clear()
    obstaculos.clear()
    checkpoint = None
    for i in range(8):
        x = 300 + i * 180
        y = random.randint(300, 500)
        plataformas.append(pygame.Rect(x, y, 100, 20))
    generar_enemigos_y_obstaculos()


# Función para generar enemigos y obstáculos
def generar_enemigos_y_obstaculos():
    global enemigos, obstaculos
    for i in range(5):
        x = random.randint(500, 1000)
        y = random.randint(300, 500)
        if random.random() < 0.5:
            enemigos.append(pygame.Rect(x, y, 30, 30))
        if random.random() < 0.3:
            obstaculos.append(pygame.Rect(x, y + 10, 30, 10))  # Obstáculos (pinchos)


# Game over
def pantalla_game_over():
    global is_game_over
    pantalla.fill(CELESTE)
    texto = fuente.render(f"Puntaje Final: {puntaje}", True, NEGRO)
    pantalla.blit(texto, (300, 200))
    texto_reiniciar = fuente.render("Presiona 'R' para reiniciar", True, NEGRO)
    pantalla.blit(texto_reiniciar, (300, 250))
    texto_salir = fuente.render("Presiona 'Esc' para salir", True, NEGRO)
    pantalla.blit(texto_salir, (300, 300))
    pygame.display.flip()

    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    esperando = False
                    reiniciar_juego()
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


# Game loop
while True:
    if is_game_over:
        pantalla_game_over()
    else:
        pantalla.fill(CELESTE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()

        # Movimiento
        if teclas[pygame.K_SPACE] and en_el_suelo:
            vel_y = salto
        if teclas[pygame.K_RIGHT]:
            jugador.x += vel_mov
        if teclas[pygame.K_LEFT]:
            jugador.x -= vel_mov

        # Gravedad
        vel_y += gravedad
        jugador.y += vel_y
        en_el_suelo = False

        # Cámara
        camara_x = jugador.x - 100
        offset_x = -camara_x

        # Colisiones
        for p in plataformas:
            if jugador.colliderect(p):
                if vel_y > 0 and jugador.bottom <= p.bottom:
                    jugador.bottom = p.top
                    vel_y = 0
                    en_el_suelo = True

        # Generar nuevas plataformas
        plataformas = [p for p in plataformas if p.x + p.width > camara_x - 200]
        if plataformas[-1].x < camara_x + WIDTH:
            x = plataformas[-1].x + random.randint(160, 220)
            y = random.randint(250, 500)
            plataformas.append(pygame.Rect(x, y, 100, 20))
            if random.random() < 0.5:
                monedas.append(pygame.Rect(x + 40, y - 30, 15, 15))
            if random.random() < 0.3:
                enemigos.append(pygame.Rect(x + 30, y - 30, 30, 30))

        # Movimiento enemigos
        for enemigo in enemigos:
            enemigo.x -= 1

        # Recolectar monedas
        for moneda in monedas[:]:
            if jugador.colliderect(moneda):
                monedas.remove(moneda)
                puntaje += 1

        # Enemigos colisión
        for enemigo in enemigos:
            if jugador.colliderect(enemigo):
                is_game_over = True

        # Obstáculos (pinchos)
        for obstaculo in obstaculos:
            if jugador.colliderect(obstaculo):
                is_game_over = True

        # Eliminar objetos viejos
        monedas = [m for m in monedas if m.x + m.width > camara_x - 100]
        enemigos = [e for e in enemigos if e.x + e.width > camara_x - 100]

        # Dibujar plataformas, monedas, enemigos y jugador
        for p in plataformas:
            pygame.draw.rect(pantalla, VERDE if p.y < 550 else GRIS,
                             pygame.Rect(p.x + offset_x, p.y, p.width, p.height))

        for moneda in monedas:
            pygame.draw.circle(pantalla, AMARILLO, (moneda.x + offset_x + 7, moneda.y + 7), 7)

        for enemigo in enemigos:
            pygame.draw.rect(pantalla, ROJO,
                             pygame.Rect(enemigo.x + offset_x, enemigo.y, enemigo.width, enemigo.height))

        for obstaculo in obstaculos:
            pygame.draw.rect(pantalla, ROSA,
                             pygame.Rect(obstaculo.x + offset_x, obstaculo.y, obstaculo.width, obstaculo.height))

        pygame.draw.rect(pantalla, NEGRO, pygame.Rect(jugador.x + offset_x, jugador.y, jugador.width, jugador.height))

        # Puntaje
        texto = fuente.render(f"Puntos: {puntaje}", True, NEGRO)
        pantalla.blit(texto, (10, 10))

        pygame.display.flip()
        reloj.tick(60)




