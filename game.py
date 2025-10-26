# -----------------------------------------------------------------------
# PASO 1 - Importar las librerías necesarias
# -----------------------------------------------------------------------

# importar la librería pygame y sys para manejar el sistema
import pygame # para gráficos y sonido
import sys    # para salir del programa
import random # para generar números aleatorios
import math   # para funciones matemáticas
import glob   # para cargar múltiples archivos de imagen

# iniciarr pygame
pygame.init()

# cargar y reproducir música de fondo
pygame.mixer.init()
pygame.mixer.music.load("assets/song/menu.mp3")
pygame.mixer.music.set_volume(0.5)  # Volumen del 0.0 al 1.0
pygame.mixer.music.play(-1)  # -1 = bucle infinito

try:
    # cargar sonido para pieza colocada
    sonido_pieza_colocada = pygame.mixer.Sound("assets/song/slap.mp3")
    sonido_pieza_colocada.set_volume(0.5)
    
    # cargar sonido para rotación de pieza
    sonido_rotacion = pygame.mixer.Sound("assets/song/rotave.wav")
    
except FileNotFoundError:
    print("Error: No se encontró el archivo de sonido para pieza colocada.")
    sonido_pieza_colocada = None
    sonido_rotacion = None
    
try:
    # cargar sonido para pieza colocada
    sonido_pieza_colocada = pygame.mixer.Sound("assets/song/slap.mp3")
    sonido_pieza_colocada.set_volume(0.5)
    
    # cargar sonido para rotación de pieza
    sonido_rotacion = pygame.mixer.Sound("assets/song/rotave.wav")
    
except FileNotFoundError:
    print("Error: No se encontró el archivo de sonido para pieza colocada.")
    sonido_pieza_colocada = None
    sonido_rotacion = None    

try:
    # cargar sonido para coincidencia
    sonido_coincidencia = pygame.mixer.Sound("assets/song/beep.wav")
    sonido_coincidencia.set_volume(0.5)
    
     # --- AÑADE ESTO ---
    sonido_game_over = pygame.mixer.Sound("assets/song/game_over.wav") 
    
except FileNotFoundError:
    print("Error: No se encontró el archivo de sonido para pieza colocada.")
    sonido_coincidencia = None
    sonido_coincidencia = None    

# cargar fuente retro
try:
    fuente_retro_pequeña = pygame.font.Font("assets/fonts/Creepster-Regular.ttf", 20)
    fuente_retro_media = pygame.font.Font("assets/fonts/Creepster-Regular.ttf", 30)
    fuente_retro_grande = pygame.font.Font("assets/fonts/Creepster-Regular.ttf", 40)
    fuente_retro_titulo = pygame.font.Font("assets/fonts/Creepster-Regular.ttf", 200) # <-- ¡NUEVA FUENTE PARA EL TÍTULO!
    
except FileNotFoundError:
    print("Error: No se encontró la fuente retro. Usando la fuente predeterminada de Pygame.")
    fuente_retro_pequeña = pygame.font.Font(None, 20) # Fuente predeterminada
    fuente_retro_media = pygame.font.Font(None, 30)
    fuente_retro_grande = pygame.font.Font(None, 40)

# -----------------------------------------------------------------------
# PASO 2 - Configurar la ventana del juego
# -----------------------------------------------------------------------

# --- CORRECCIÓN: PRIMERO CREA LA PANTALLA ---
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
ancho_pantalla, altura_pantalla = screen.get_size()
pygame.display.set_caption("Juego de Columnas - El Juego de las Piezas")

# --- Y LUEGO CARGA LAS IMÁGENES ---
# Cargar todos los frames del fondo animado
frames_fondo = []
for archivo in sorted(glob.glob("assets/output_dir/frame_*.png")):  # ajusta la ruta si es necesario
    frame = pygame.image.load(archivo).convert() 
    frame = pygame.transform.scale(frame, (ancho_pantalla, altura_pantalla))
    frames_fondo.append(frame)
    
# cargar imagen game over
try:
    imagen_game_over = pygame.image.load("assets/fin_juego.jpg").convert_alpha()
except FileNotFoundError:
    print("Advertencia: No se encontró la imagen 'game_over.png'.")
    imagen_game_over = None # Para que el juego no se detenga si falta

# Variables para controlar la animación
indice_fondo = 0
velocidad_fondo = 0.25  # controla qué tan rápido cambia el fondo

# definir el título de la ventana
pygame.display.set_caption("Juego de Columnas - El Jueo de las Piezas")

# definir colores
color_fondo = (40, 43, 48)           # color negro
color_cuadricula = (106, 109, 120)   # se usara para dibujar la cuadrícula

# color para la capa semitransparente
color_capa = (0, 0, 0, 180)

# --- constantes del tablero
tamaño_celdas = 60                  # tamaño de cada celda en píxeles
tablero_columnas = 8                # número de columnas del tablero
tablero_filas = 12                  # número de filas del tablero

# variables del juego

puntuacion = 0
tiempo_inicial = pygame.time.get_ticks() # tiempo en milisegundos

# --- colores pieza ---
colores_piezas = [
    (255, 179, 186),   # Rosa pastel
    (186, 225, 255),   # Azul pastel
    (186, 255, 201),   # Verde menta
    (255, 223, 186),   # Durazno
    (255, 255, 186),   # Amarillo pastel
    (221, 186, 255)    # Lavanda
]

# cargar imágenes de gemas
nombre_gemas = ["Icon1.png", "Icon7.png", "Icon12.png", "Icon13.png", "Icon14.png", "Icon25.png"]

# diccionario para almacenar las imágenes de las gemas
GEMAS = {}
for i, nombre_archivo in enumerate(nombre_gemas):
    # el 'i+1' es para que los colores empiecen en 1 y no en 0
    clave = i + 1
    # cargar la imagen desde la carpeta assets
    ruta_completa = f"assets/{nombre_archivo}"
    imagen = pygame.image.load(ruta_completa).convert_alpha() # convert_alpha para manejar transparencias
    
    # escalar la imagen al tamaño de las celdas
    GEMAS[clave] = pygame.transform.scale(imagen, (tamaño_celdas, tamaño_celdas))

# --- clase para las piezas del juego
class Pieza:
    def __init__(self, col, row):
        self.col = col
        self.row = row
    
        self.colores = [
            random.choice(list(GEMAS.keys())),  # color de la gema superior
            random.choice(list(GEMAS.keys())),  # color de la gema del medio
            random.choice(list(GEMAS.keys()))   # color de la gema inferior
    ]
    
    def rotar(self):
        """
        Toma el ultimo elemento de la lista y lo mueve al principio
        Transforma [A, B, C] en [C, A, B]    
        """
        
        # Esta línea es un truco de Python:
        # self.colores[-1]  -> toma el último elemento
        # self.colores[:-1] -> toma todos los elementos EXCEPTO el último
        self.colores = [self.colores[-1]] + self.colores[:-1]

# creacion del tablero que contiene filas (tablero_filas)
# 0 significa celda vacía, 1 significa celda ocupada
tablero = [[0 for _ in range(tablero_columnas)] for _ in range(tablero_filas)] # _ es una variable temporal

# función para dibujar la cuadrícula del tablero
def dibujar_tablero_y_piezas(surface, matriz_tablero):
    
    # --- CÁLCULO DINÁMICO DEL CENTRO ---
    
    ancho_cuadricula = tablero_columnas * tamaño_celdas # Ancho total de la cuadrícula en píxeles
    alto_cuadricula = tablero_filas * tamaño_celdas # Alto total de la cuadrícula en píxeles
    
    # Se calcula la posición para que quede centrada en la pantalla
    inicio_x = (ancho_pantalla - ancho_cuadricula) // 2
    inicio_y = (altura_pantalla - alto_cuadricula) // 2

    # --- Fondo semitransparente detrás de la cuadrícula ---
    capa_tablero = pygame.Surface(
        (tablero_columnas * tamaño_celdas, tablero_filas * tamaño_celdas), 
        pygame.SRCALPHA
    )
    capa_tablero.fill((0, 0, 0, 80))  # (R, G, B, ALPHA) → 60 es una opacidad leve
    surface.blit(capa_tablero, (inicio_x, inicio_y))

    # --- Parte 1: Dibujar la cuadrícula completa ---
    for r in range(tablero_filas):
        for c in range(tablero_columnas):
            x = inicio_x + c * tamaño_celdas
            y = inicio_y + r * tamaño_celdas
            cell_rect = pygame.Rect(x, y, tamaño_celdas, tamaño_celdas)
            pygame.draw.rect(surface, color_cuadricula, cell_rect,1)

    # --- Parte 2: Dibujar las gemas ---
    for r, row in enumerate(matriz_tablero):
        for c, cell_value in enumerate(row):
            if cell_value != 0:
                x = inicio_x + c * tamaño_celdas
                y = inicio_y + r * tamaño_celdas
                imagen_gema = GEMAS[cell_value]
                surface.blit(imagen_gema, (x, y))
        
def posicion_es_valida(tablero, pieza):
    for i in range(3):
        fila = pieza.row + i
        columna = pieza.col

        # condición 1: fuera de los límites
        if not (0 <= columna < tablero_columnas and 0 <= fila < tablero_filas):
            return False

        # condición 2: la celda ya está ocupada
        if fila >= 0 and tablero[fila][columna] != 0:
            return False

    return True

def buscar_y_eliminar_coincidencia(tablero):
    """
    Busca coincidencia de 3 o mas gemas en el tablero
    """
    coordenadas_a_eliminar = set()
    
    # --- busqueda horizontal ---
    for fila in range (tablero_filas):
        for columna in range (tablero_columnas - 2):
            if tablero[fila][columna] != 0 and tablero [fila][columna] == tablero [fila][columna+1] == tablero [fila][columna+2]:
                coordenadas_a_eliminar.add((fila, columna))
                coordenadas_a_eliminar.add((fila, columna+1))
                coordenadas_a_eliminar.add((fila, columna+2))
                
    # --- busqueda vertical ---
    for fila in range (tablero_filas - 2):
        for columna in range (tablero_columnas):
            if tablero[fila][columna] != 0 and tablero [fila][columna] == tablero [fila+1][columna] == tablero [fila+2][columna]:
                coordenadas_a_eliminar.add((fila, columna))
                coordenadas_a_eliminar.add((fila+1, columna))
                coordenadas_a_eliminar.add((fila+2, columna))
                
    # --- busqueda diagonal (arriba-izquierda a abajo-derecha) ---
    for fila in range(tablero_filas - 2):
        for columna in range(tablero_columnas - 2):
            if tablero[fila][columna] != 0 and tablero[fila][columna] == tablero[fila+1][columna+1] == tablero[fila+2][columna+2]:
                coordenadas_a_eliminar.add((fila, columna))
                coordenadas_a_eliminar.add((fila+1, columna+1))
                coordenadas_a_eliminar.add((fila+2, columna+2))
                
    # --- busqueda diagonal (abajo izquierda a arriba-derecha) ---
    for fila in range(2, tablero_filas): 
        for columna in range(tablero_columnas - 2):
            if tablero[fila][columna] != 0 and tablero[fila][columna] == tablero[fila-1][columna+1] == tablero[fila-2][columna+2]:
                coordenadas_a_eliminar.add((fila, columna))
                coordenadas_a_eliminar.add((fila-1, columna+1))
                coordenadas_a_eliminar.add((fila-2, columna+2))
                
    # si se encontro coincidencia
    if coordenadas_a_eliminar:
        global puntuacion
        for fila, columna in coordenadas_a_eliminar:
            tablero[fila][columna] = 0
        puntuacion += len(coordenadas_a_eliminar) * 50
        if sonido_coincidencia:
            sonido_coincidencia.play()
        return True
    
    return False

def aplicar_gravedad(tablero):
    """
    Hace que las gemas caigan para llenar los espacios vacíos (0) en el tablero.
    """
    for columna in range(tablero_columnas):
        # Creamos una nueva columna sin los espacios vacíos
        columna_temporal = []
        for fila in range(tablero_filas):
            if tablero[fila][columna] != 0:
                columna_temporal.append(tablero[fila][columna])
        
        # Rellenamos los espacios vacíos en la parte superior
        espacios_vacios = tablero_filas - len(columna_temporal)
        nueva_columna = [0] * espacios_vacios + columna_temporal
        
        # Actualizamos la columna en el tablero original
        for fila in range(tablero_filas):
            tablero[fila][columna] = nueva_columna[fila]
                                    
# primera pieza
pieza_actual = Pieza(col=tablero_columnas//2, row=0)

# segunda siguiente
pieza_siguiente = Pieza(col=tablero_columnas//2, row=0)

# configurar un temporizador para la caida de las piezas
evento_caida = pygame.USEREVENT + 1
pygame.time.set_timer(evento_caida, 800) # cada 800 ms
    
# -----------------------------------------------------------------------
# PASO 3 - Bucle principal del juego
# -----------------------------------------------------------------------
estado = 'menu'
running = True
clock = pygame.time.Clock()

# variables para la animacion del titulo del menu
tiempo_animacion = 0

while running:
    # --- 1. MANEJO DE EVENTOS (UN SOLO BUCLE PARA TODO) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- Manejo de eventos específico para cada estado ---
        if estado == 'menu':
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Obtenemos los rects de los botones para la colisión
                iniciar_rect = fuente_retro_media.render("INICIAR", True, (0,0,0)).get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2 - 40))
                salir_rect = fuente_retro_media.render("SALIR", True, (0,0,0)).get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2 + 40))
                
                if iniciar_rect.collidepoint(event.pos):
                    estado = 'jugando'
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load("assets/song/theme.wav")
                    pygame.mixer.music.play(-1)
                    # Reiniciar estado del juego
                    tiempo_inicial = pygame.time.get_ticks()
                    puntuacion = 0
                    tablero = [[0 for _ in range(tablero_columnas)] for _ in range(tablero_filas)]
                    pieza_actual = Pieza(col=tablero_columnas//2, row=0)
                    pieza_siguiente = Pieza(col=tablero_columnas//2, row=0)
                
                if salir_rect.collidepoint(event.pos):
                    running = False

        elif estado == 'jugando':
            if event.type == pygame.KEYDOWN:
                # --- Tu código de movimiento por teclado ---
                if event.key == pygame.K_LEFT:
                    pieza_actual.col -= 1
                    if not posicion_es_valida(tablero, pieza_actual):
                        pieza_actual.col += 1
                if event.key == pygame.K_RIGHT:
                    pieza_actual.col += 1
                    if not posicion_es_valida(tablero, pieza_actual):
                        pieza_actual.col -= 1
                if event.key == pygame.K_DOWN:
                    pieza_actual.row += 1
                    if not posicion_es_valida(tablero, pieza_actual):
                        pieza_actual.row -= 1
                if event.key == pygame.K_z:
                    pieza_actual.rotar()
                    if sonido_rotacion:
                        sonido_rotacion.play()
                    if not posicion_es_valida(tablero, pieza_actual):
                        pieza_actual.rotar()
                        pieza_actual.rotar()

            if event.type == evento_caida and estado == 'jugando':
                pieza_actual.row += 1
                if not posicion_es_valida(tablero, pieza_actual):
                    pieza_actual.row -= 1
                    if sonido_pieza_colocada:
                        sonido_pieza_colocada.play()
                    
                    # Fija la pieza al tablero
                    for i in range(3):
                        fila = pieza_actual.row + i
                        columna = pieza_actual.col
                        if 0 <= fila < tablero_filas:
                            tablero[fila][columna] = pieza_actual.colores[i]
                            
                    # --- BUCLE DE COMBOS ---
                    while True:
                        coincidencias_encontradas = buscar_y_eliminar_coincidencia(tablero)
                        if coincidencias_encontradas:
                            # Pausa y redibuja para que el jugador vea la eliminación y la caída
                            pygame.display.flip()
                            pygame.time.wait(300) # Pausa de 300 ms
                            aplicar_gravedad(tablero)
                            dibujar_tablero_y_piezas(screen, tablero) # Redibuja el tablero actualizado
                            pygame.display.flip()
                            pygame.time.wait(300)
                        else:
                            break # Si no hay más coincidencias, sal del bucle de combos
                    
                    # Crea la nueva pieza
                    pieza_actual = pieza_siguiente
                    pieza_siguiente = Pieza(col=tablero_columnas // 2, row=0)
                    
                    # Comprueba si el juego ha terminado
                    if not posicion_es_valida(tablero, pieza_actual):
                        print("¡Juego Terminado!")
                        estado = 'game_over' # <-- Cambiamos al nuevo estado
                        
                        # Guardamos el momento exacto en que termina el juego
                        tiempo_game_over_inicio = pygame.time.get_ticks() 
                        
                        # Opcional: Detener la música del juego y poner un sonido de "Game Over"
                        pygame.mixer.music.stop()
                        if sonido_game_over:
                            sonido_game_over.play()                            

    # --- 2. LÓGICA DE DIBUJO Y ESTADOS (SEPARADA DE LOS EVENTOS) ---
    if estado == 'menu':
        # Dibuja el fondo
        screen.blit(frames_fondo[int(indice_fondo)], (0, 0))
        indice_fondo = (indice_fondo + velocidad_fondo) % len(frames_fondo)
        
        # Dibuja el título animado
        tiempo_animacion += 0.1
        desplazamiento_y = math.sin(tiempo_animacion) * 10
        titulo_surface = fuente_retro_titulo.render("COLUMNS", True, (255, 255, 255)) 
        titulo_rect = titulo_surface.get_rect(center=(ancho_pantalla / 2, altura_pantalla / 4 + desplazamiento_y))
        screen.blit(titulo_surface, titulo_rect)
        
        # Dibuja el botón "Iniciar"
        mouse_pos = pygame.mouse.get_pos()
        iniciar_texto_suface = fuente_retro_media.render("INICIAR", True, (255, 255, 255))
        iniciar_rect = iniciar_texto_suface.get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2 - 40))
        if iniciar_rect.collidepoint(mouse_pos):
            iniciar_texto_suface = fuente_retro_media.render("INICIAR", True, (0, 255, 0))
        screen.blit(iniciar_texto_suface, iniciar_rect)
        
        # Dibuja el botón "Salir"
        mouse_pos = pygame.mouse.get_pos()
        salir_texto_suface = fuente_retro_media.render("SALIR", True, (255, 255, 255))
        salir_rect = salir_texto_suface.get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2 + 40))
        if salir_rect.collidepoint(mouse_pos):
            salir_texto_suface = fuente_retro_media.render("SALIR", True, (0, 255, 0))
        screen.blit(salir_texto_suface, salir_rect)
        
    elif estado == 'game_over':
        # --- NUEVO BLOQUE PARA DIBUJAR LA PANTALLA DE GAME OVER ---
        screen.blit(frames_fondo[int(indice_fondo)], (0, 0))
        indice_fondo = (indice_fondo + velocidad_fondo) % len(frames_fondo)
        
        if imagen_game_over:
            # Dibuja la imagen centrada
            rect_go = imagen_game_over.get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2))
            screen.blit(imagen_game_over, rect_go)
        else:
            # Texto de fallback si la imagen no carga
            texto_go = fuente_retro_titulo.render("GAME OVER", True, (255, 0, 0))
            rect_go = texto_go.get_rect(center=(ancho_pantalla / 2, altura_pantalla / 2))
            screen.blit(texto_go, rect_go)

        # Después de 3 segundos, vuelve al menú
        if pygame.time.get_ticks() - tiempo_game_over_inicio > 8000:
            estado = 'menu'
            pygame.mixer.music.load("assets/song/menu.mp3")
            pygame.mixer.music.play(-1)

    elif estado == 'jugando':
        # --- LOGICA DEL JUEGO ---
        tablero_con_pieza = [fila[:] for fila in tablero]
        for i in range(3):
            fila = pieza_actual.row + i
            columna = pieza_actual.col
            if 0 <= fila < tablero_filas and 0 <= columna < tablero_columnas:
                tablero_con_pieza[fila][columna] = pieza_actual.colores[i]

        # Dibuja el fondo
        screen.blit(frames_fondo[int(indice_fondo)], (0, 0))
        indice_fondo = (indice_fondo + velocidad_fondo) % len(frames_fondo)
        
        # Dibuja el tablero, puntuación, tiempo, etc.
        dibujar_tablero_y_piezas(screen, tablero_con_pieza)
        
        # --- DIBUJAR PUNTUACIÓN, TIEMPO Y PIEZA SIGUIENTE ---
        
        ancho_cuadricula_juego = tablero_columnas * tamaño_celdas
        alto_cuadricula_total = tablero_filas * tamaño_celdas
        inicio_x_tablero = (ancho_pantalla - ancho_cuadricula_juego) // 2
        inicio_y_tablero = (altura_pantalla - alto_cuadricula_total) // 2
        
        # Puntuación
        texto_puntuacion_str = f"PUNTUACIÓN: {puntuacion:06d}"
        superficie_puntuacion = fuente_retro_media.render(texto_puntuacion_str, True, (255, 255, 255))
        screen.blit(superficie_puntuacion, (inicio_x_tablero, inicio_y_tablero - 60))
        
        # Tiempo
        tiempo_transcurrido_ms = pygame.time.get_ticks() - tiempo_inicial
        tiempo_segundos = tiempo_transcurrido_ms // 1000
        minutos = tiempo_segundos // 60
        segundos = tiempo_segundos % 60
        texto_tiempo_str = f"TIEMPO: {minutos:02d}:{segundos:02d}"
        superficie_tiempo = fuente_retro_media.render(texto_tiempo_str, True, (255, 255, 255))
        pos_tiempo_x = inicio_x_tablero + ancho_cuadricula_juego - superficie_tiempo.get_width()
        screen.blit(superficie_tiempo, (pos_tiempo_x, inicio_y_tablero - 60))
        
        # Pieza Siguiente
        texto_siguiente_pieza_str = "SIGUIENTE"
        superficie_siguiente_pieza = fuente_retro_pequeña.render(texto_siguiente_pieza_str, True, (255, 255, 255))
        siguiente_x_area = 1400
        siguiente_y_area = 180
        pos_titulo_siguiente_x = siguiente_x_area + (tamaño_celdas - superficie_siguiente_pieza.get_width()) // 2
        pos_titulo_siguiente_y = siguiente_y_area - 30
        screen.blit(superficie_siguiente_pieza, (pos_titulo_siguiente_x, pos_titulo_siguiente_y))
        for i in range(3):
            x_pos = 1400
            y_pos = 180 + i * tamaño_celdas
            cell_rect = pygame.Rect(x_pos, y_pos, tamaño_celdas, tamaño_celdas)
            pygame.draw.rect(screen, color_cuadricula, cell_rect, 1)
            id_gema = pieza_siguiente.colores[i]
            imagen_gema = GEMAS[id_gema]
            screen.blit(imagen_gema, (x_pos, y_pos))

    pygame.display.flip()
    clock.tick(60)

# fin del bucle principal del juego
pygame.quit()
sys.exit()