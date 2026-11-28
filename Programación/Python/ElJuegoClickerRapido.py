
# ==========================================
# 1. IMPORTAR LIBRERÍAS
# ==========================================

import pygame  # Permite crear ventanas, dibujar figuras y desarrollar juegos.
import time    # Permite trabajar con tiempos (en este código no se utiliza).

# Inicializa todos los módulos de Pygame.
pygame.init()


# ==========================================
# 2. CREAR LA VENTANA DEL PROGRAMA
# ==========================================

# Color del fondo en formato RGB.
# R = Rojo, G = Verde, B = Azul.
back = (200, 255, 255)

# Crea una ventana de 500 píxeles de ancho y 500 de alto.
mw = pygame.display.set_mode((500, 500))

# Pinta toda la ventana con el color establecido en back.
mw.fill(back)

# Crea un reloj para controlar la velocidad del programa.
clock = pygame.time.Clock()


# ==========================================
# 3. CLASE AREA: CREAR Y DIBUJAR RECTÁNGULOS
# ==========================================

class Area():

    # Constructor: se ejecuta cuando creamos un objeto Area.
    def __init__(self, x=0, y=0, width=10, height=10, color=None):

        # Crea un rectángulo con posición, ancho y alto.
        self.rect = pygame.Rect(x, y, width, height)

        # Guarda el color que tendrá el rectángulo.
        self.fill_color = color

    # Cambia el color del rectángulo.
    def color(self, new_color):
        self.fill_color = new_color

    # Dibuja el rectángulo con su color actual.
    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)

    # Dibuja el borde del rectángulo.
    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)

    # Comprueba si un punto (x, y) está dentro del rectángulo.
    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)


# ==========================================
# 4. CLASE LABEL: CREAR RECTÁNGULOS CON TEXTO
# ==========================================

# Label hereda de Area.
# Esto significa que también puede utilizar sus métodos.
class Label(Area):

    # Crea el texto que se mostrará en la tarjeta.
    def set_text(self, text, fsize=12, text_color=(0, 0, 0)):

        # Crea una imagen con el texto, su tamaño y su color.
        self.image = pygame.font.SysFont('verdana', fsize).render(
            text, True, text_color
        )

    # Dibuja la tarjeta y su texto.
    def draw(self, shift_x=0, shift_y=0):

        # Primero dibuja el fondo de la tarjeta.
        self.fill()

        # Después coloca el texto dentro de la ventana.
        # shift_x y shift_y permiten desplazar visualmente el texto.
        mw.blit(
            self.image,
            (self.rect.x + shift_x, self.rect.y + shift_y)
        )


# ==========================================
# 5. DEFINIR LOS COLORES
# ==========================================

RED = (255, 0, 0)
GREEN = (0, 255, 51)
YELLOW = (255, 255, 0)
DARK_BLUE = (0, 0, 100)
BLUE = (80, 80, 255)


# ==========================================
# 6. CREAR LAS TARJETAS
# ==========================================

# Lista donde guardaremos las tarjetas.
cards = []

# Cantidad de tarjetas que tendrá el juego.
num_cards = 4

# Posición horizontal inicial de la primera tarjeta.
x = 70

# Repetimos el proceso cuatro veces.
for i in range(num_cards):

    # Creamos una tarjeta con:
    # x = posición horizontal.
    # 170 = posición vertical.
    # 70 = ancho.
    # 100 = alto.
    # YELLOW = color amarillo.
    new_card = Label(x, 170, 70, 100, YELLOW)

    # Dibujamos un borde azul de 10 píxeles.
    new_card.outline(BLUE, 10)

    # Asignamos el texto CLICK con tamaño 26.
    new_card.set_text('CLICK', 26)

    # Guardamos la tarjeta en la lista.
    cards.append(new_card)

    # Aumentamos la posición horizontal en 100 píxeles.
    # Así cada tarjeta aparece separada de la anterior.
    x = x + 100


# ==========================================
# 7. CONFIGURAR EL TIEMPO
# ==========================================

# Variable que controla cuánto tiempo esperamos
# antes de seleccionar otra tarjeta.
wait = 0

# Importamos randint para generar números aleatorios.
from random import randint


# ==========================================
# 8. BUCLE PRINCIPAL DEL JUEGO
# ==========================================

# Este ciclo se ejecuta continuamente.
while True:

    # Si wait es igual a cero, seleccionamos otra tarjeta.
    if wait == 0:

        # Reiniciamos el contador a 20.
        wait = 20

        # Elegimos una tarjeta aleatoria entre 1 y 4.
        click = randint(1, num_cards)

        # Recorremos todas las tarjetas.
        for i in range(num_cards):

            # Pintamos cada tarjeta de amarillo.
            cards[i].color((255, 255, 0))

            # Comprobamos si esta es la tarjeta seleccionada.
            if (i + 1) == click:

                # Dibujamos la tarjeta desplazada 10 píxeles
                # horizontalmente y 40 verticalmente.
                cards[i].draw(10, 40)

            else:

                # Si no fue seleccionada, la dibujamos normal.
                cards[i].fill()

    else:

        # Si todavía hay tiempo de espera,
        # reducimos el contador en uno.
        wait -= 1

    # Actualizamos la pantalla para mostrar los cambios.
    pygame.display.update()

    # Controlamos el programa a 40 ciclos por segundo.
    clock.tick(40)
