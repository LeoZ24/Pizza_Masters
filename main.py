import pgzrun
import random
import time

TITLE = "Pizza Masters"  # Título de su proyecto de juego
FPS = 15  # Número de fotogramas por segundo

mode = 1

gem_counter = 100

# Objetos
cell0 = Actor('tile_0', size=(75, 75))
cell1 = Actor('tile_01', size=(75, 75))
cell2 = Actor("tile_02", size=(75, 75))
cell3 = Actor("tile_03", size=(75, 75))
cell4 = Actor("tile_04", size=(75, 75))
cell5 = Actor("tile_05", size=(75, 75))
cell6 = Actor("tile_06", size=(75, 75))
cell7 = Actor("tile_07", size=(75, 75))
cell8 = Actor("tile_08", size=(75, 75))
cell20 = Actor("tile_20", size=(75, 75))
cell21 = Actor("tile_21", size=(75, 75))
cell22 = Actor("tile_22", size=(75, 75))

size_w = 9  # Anchura del campo en celdas
size_h = 9  # Altura del campo en celdas
WIDTH = 1050
HEIGHT = 750

velocidad = 0.51
TiempoMax = 15

VelocidadMejoras = 0
PrecioVelocidad = 75

TiempoMejoras = 0
PrecioTiempo = 50

ToppingsMejoras = 0
PrecioToppings = 30

Tiempo = TiempoMax

Pantalla_de_Inicio = Actor("pizza_masters", size=(1050, 750))

my_map = [[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,-1,-1], 
        [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,-1,-1], 
        [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,-1,-1],
        [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,-1,-1], 
        [21, -1, -1, 7, 8, -1, -1, -1, -1, -1, -1, 22, 4, 4], 
        [20, -1, -1, -1, -1, -1, 2, 2, -1, -1, -1, 20, 3, 3], 
        [3, -1, -1, -1, -1, -1, -1, -1, -1, 4, 4, 3, 3, 3], 
        [3, 4, -1, -1, -1, -1, -1, -1, -1, 3, 3, 3, 3, 3], 
        [3, 3, 4, 4, -1, 5, -1, -1, 4, 3, 3, 3, 3, 3], 
        [3, 3, 3, 3, -2, 6, 5, -2, 3, 3, 3, 3, 3, 3]]

# Personajes
char = Actor("pizza_right", size=(75, 82),center =(37.5,41))
gem = Actor("gem", size=(30,30),center =(900,30))
gemBg = Actor("gembg", size=(180,40),center =(960,30))
Tienda = Actor("tienda", size=(975,675),center =(525,375))

ToppingBg = Actor("gembg",size = (140,40), center = (75,30))

BuyTiempo = Actor("buy", size=(60,60),center =(750,230))
BuyVelocidad = Actor("buy", size=(60,60),center =(750,358))
BuyToppings = Actor("buy", size=(60,60),center =(750,490))
BuySalto = Actor("buy", size=(60,60),center =(750,620))

Not_UpgradedTiempo1 = Actor("not_upgraded", size=(70,60),center =(390,230))
Not_UpgradedTiempo2 = Actor("not_upgraded", size=(70,60),center =(480,230))
Not_UpgradedTiempo3 = Actor("not_upgraded", size=(70,60),center =(570,230))
Not_UpgradedTiempo4 = Actor("not_upgraded", size=(70,60),center =(660,230))

Not_UpgradedVelocidad1 = Actor("not_upgraded", size=(70,60),center =(390,358))
Not_UpgradedVelocidad2 = Actor("not_upgraded", size=(70,60),center =(480,358))
Not_UpgradedVelocidad3 = Actor("not_upgraded", size=(70,60),center =(570,358))
Not_UpgradedVelocidad4 = Actor("not_upgraded", size=(70,60),center =(660,358))

Not_UpgradedToppings1 = Actor("not_upgraded", size=(70,60),center =(390,490))
Not_UpgradedToppings2 = Actor("not_upgraded", size=(70,60),center =(480,490))
Not_UpgradedToppings3 = Actor("not_upgraded", size=(70,60),center =(570,490))
Not_UpgradedToppings4 = Actor("not_upgraded", size=(70,60),center =(660,490))

Not_UpgradedSalto = Actor("not_upgraded", size=(300,60),center =(525,620))

Xrandom = random.randint(-30,30)
Yrandom = random.randint(-75,-50)
# Variables para movimiento
ultimo_tiempo = time.time()
ultimo_salto = time.time()
ultimo_tiempo_gravedad = time.time()
ultimo_tiempo_gravedad_topping = time.time()
ultimo_tiempo_temporizador = time.time()
ultimo_x, ultimo_y = char.x, char.y  # Posición anterior del personaje

# Variable para controlar el salto
en_salto = False
ultimo_tiempo_salto = time.time()

MaxToppings = 3
CantidadToppingsActuales = 0

ToppingsIcon = Actor("toppingsicon", size = (40,40),center = (35,30))

#Toppings
Pepperoni = Actor("pepperoni", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Pina = Actor("pina", size=(60,60),center =(random.randint(35,1015),random.randint(-1875,-50)))
Hongo = Actor("hongo", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Chile = Actor("chile", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Jamon = Actor("jamon", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Queso = Actor("queso", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Bomba = Actor("bomba", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Banano = Actor("banano", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Carne = Actor("carne", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))
Pez = Actor("pez", size=(50,50),center =(random.randint(35,1015),random.randint(-1875,-50)))

Toppings = {}

#Positivos
Toppings[Pepperoni] = 30
Toppings[Queso] = 30
Toppings[Jamon] = 25
Toppings[Carne] = 20
Toppings[Hongo] = 15

#Negativos
Toppings[Banano] = -5
Toppings[Pina] = -15
Toppings[Pez] = -20
Toppings[Bomba] = -30

ultimo_tiempo_topping = time.time()

Topping_index = char.collidelist(list(Toppings.keys()))
Topping = list(Toppings.keys())[Topping_index]
TamanoFont = 0
Topping_Actual_Valor = 100
Topping_Actual_Valor_Es_Positivo = "+"

ultimo_tiempo_toping_actual_valor = time.time()

if Topping_Actual_Valor >= 99:
    TamanoFont = 1
else:
    TamanoFont = 25

def map_draw():
    for i in range(len(my_map)):
        for j in range(len(my_map[0])):
            if my_map[i][j] == 0:
                cell0.left = cell0.width * j
                cell0.top = cell0.height * i
                cell0.draw()
            elif my_map[i][j] == 1:
                cell1.left = cell1.width * j
                cell1.top = cell1.height * i
                cell1.draw()
            elif my_map[i][j] == 2:
                cell2.left = cell2.width * j
                cell2.top = cell2.height * i
                cell2.draw()  
            elif my_map[i][j] == 3:
                cell3.left = cell3.width * j
                cell3.top = cell3.height * i
                cell3.draw() 
            elif my_map[i][j] == 4:
                cell4.left = cell4.width * j
                cell4.top = cell4.height * i
                cell4.draw() 
            elif my_map[i][j] == 5:
                cell5.left = cell5.width * j
                cell5.top = cell5.height * i
                cell5.draw() 
            elif my_map[i][j] == 6:
                cell6.left = cell6.width * j
                cell6.top = cell6.height * i
                cell6.draw() 
            elif my_map[i][j] == 7:
                cell7.left = cell7.width * j
                cell7.top = cell7.height * i
                cell7.draw() 
            elif my_map[i][j] == 8:
                cell8.left = cell8.width * j
                cell8.top = cell8.height * i
                cell8.draw() 
            elif my_map[i][j] == 20:
                cell20.left = cell20.width * j
                cell20.top = cell20.height * i
                cell20.draw() 
            elif my_map[i][j] == 21:
                cell21.left = cell21.width * j
                cell21.top = cell21.height * i
                cell21.draw()  
            elif my_map[i][j] == 22:
                cell22.left = cell22.width * j
                cell22.top = cell22.height * i
                cell22.draw()

def draw():
    global mode
    global Toppings
    global Xrandom 
    global Yrandom
    global CantidadToppingsActuales
    global MaxToppings
    global WIDTH, HEIGHT

    if mode == 1:
        WIDTH = 1050
        HEIGHT = 675
        Pantalla_de_Inicio.draw()
        char.x = 37.5
        char.y = 41

    elif mode == 2:
        screen.fill("#434a5f")
        WIDTH = cell0.width * size_w
        HEIGHT = cell0.height * size_h
        map_draw()
        gemBg.draw()
        ToppingBg.draw()
        gem.draw()
        screen.draw.text(str(gem_counter), center=(975, 30), color = 'white', fontsize = 25)
        screen.draw.text(str(Tiempo), center=(525, 30), color = 'white', fontsize = 25)
        
        ToppingsIcon.draw()
        
        screen.draw.text(str(CantidadToppingsActuales) + " / " + str(MaxToppings),center=(90, 30),color='white',fontsize=25)
        screen.draw.text(Topping_Actual_Valor_Es_Positivo + str(Topping_Actual_Valor), center=(char.x + Xrandom, char.y + Yrandom), color = 'white', fontsize = TamanoFont)

        for topping in Toppings:
            topping.draw()
        
        char.draw()
        
    elif mode == 3:
        char.x = 37.5
        char.y = 41
        Tienda.draw()
        gemBg.draw()
        ToppingBg.draw()
        gem.draw()
        screen.draw.text(str(gem_counter), center=(975, 30), color = 'white', fontsize = 25)
        screen.draw.text(str(PrecioVelocidad), center = (535,305), color = "white", fontsize = 25 )
        screen.draw.text(str(PrecioTiempo), center = (535,177), color = "white", fontsize = 25 )
        screen.draw.text(str(PrecioToppings), center = (535,438), color = "white", fontsize = 25 )
        
        BuyTiempo.draw()
        BuyVelocidad.draw()
        BuySalto.draw()
        BuyToppings.draw()
        ToppingsIcon.draw()
        screen.draw.text(str(CantidadToppingsActuales) + " / " + str(MaxToppings),center=(90, 30),color='white',fontsize=25)

        Not_UpgradedSalto.draw()
        Not_UpgradedTiempo1.draw()
        Not_UpgradedTiempo2.draw()
        Not_UpgradedTiempo3.draw()
        Not_UpgradedTiempo4.draw()
        
        Not_UpgradedVelocidad1.draw()
        Not_UpgradedVelocidad2.draw()
        Not_UpgradedVelocidad3.draw()
        Not_UpgradedVelocidad4.draw()
        
        Not_UpgradedToppings1.draw()
        Not_UpgradedToppings2.draw()
        Not_UpgradedToppings3.draw()
        Not_UpgradedToppings4.draw()


# Función de gravedad que verifica si debajo del personaje hay tile -1 (aire)
def Gravedad():
    char_col = int(char.x // cell0.width)  # Columna en la que está el personaje
    char_row = int(char.y // cell0.height)  # Fila en la que está el personaje
    
    # Verificamos si hay un tile debajo del personaje y si es -1 (aire)
    if char_row + 1 < len(my_map) and (my_map[char_row + 1][char_col] <= -1 or my_map[char_row + 1][char_col] > 19):
        char.y += cell0.height # Mueve al personaje hacia abajo si está en el aire
        
def update(dt):
    global mode
    global ultimo_tiempo
    global ultimo_tiempo_gravedad, ultimo_tiempo_gravedad_topping
    global ultimo_salto
    global ultimo_x, ultimo_y
    global en_salto, ultimo_tiempo_salto
    global velocidad
    global ultimo_tiempo_temporizador
    global Tiempo
    global TiempoMax
    global Toppings
    global gem_counter
    global ultimo_tiempo_topping
    global Topping_Actual_Valor
    global TamanoFont
    global Topping_Actual_Valor_Es_Positivo
    global ultimo_tiempo_toping_actual_valor
    global Xrandom
    global Yrandom
    global CantidadToppingsActuales
    global MaxToppings

    if mode == 1 and keyboard.enter:
        mode = 2
    elif mode == 2:
        Topping_index = char.collidelist(list(Toppings.keys()))

        if Topping_index != -1:
            Xrandom = random.randint(-30,30)
            Yrandom = random.randint(-75,-50)
            
            Topping = list(Toppings.keys())[Topping_index]
            
            Topping_Actual_Valor = Toppings[Topping]
            
            gem_counter = gem_counter + Toppings[Topping]
            Topping.x = 2000
            Topping.y = -2000
            
            CantidadToppingsActuales = CantidadToppingsActuales + 1

            if Topping_Actual_Valor >= 99:
                TamanoFont = 1
            else:
                TamanoFont = 25
                    
                if Topping_Actual_Valor >= 0:
                    Topping_Actual_Valor_Es_Positivo = "+"
                else:
                    Topping_Actual_Valor_Es_Positivo = ""

        if time.time() - ultimo_tiempo_gravedad_topping >= 0.6:
            # Aplica gravedad y rotación a cada topping (clave del diccionario)
            for Topping in Toppings:
                Topping.y += cell0.height  # Mueve el topping hacia abajo
                Topping.angle += random.randint(15, 60)  # Rota el topping
        
                # Si el topping sale de la pantalla, reasigna su posición
                if Topping.y >= 800:
                    Topping.y = random.randint(-1875, -50)
                    Topping.x = random.randint(35, 1015)

            # Actualiza el tiempo del último movimiento por gravedad
            ultimo_tiempo_gravedad_topping = time.time()

        # Compara el tiempo actual con el último tiempo registrado
        if time.time() - ultimo_tiempo_gravedad >= 0.5:
            Gravedad()
            ultimo_tiempo_gravedad = time.time()  # Actualiza el último tiempo

        # Guarda la posición actual antes de mover
        ultimo_x, ultimo_y = char.x, char.y

        # Manejo del movimiento continuo
        if keyboard.right and char.x + cell0.width < WIDTH:
            if time.time() - ultimo_tiempo >= velocidad:
                char.x += cell0.width
                ultimo_tiempo = time.time()  # Actualiza el último tiempo
                char.image = 'pizza_right'
        elif keyboard.left and char.x > cell0.width:
            if time.time() - ultimo_tiempo >= velocidad:
                char.x -= cell0.width
                ultimo_tiempo = time.time() # Actualiza el último tiempo
                char.image = 'pizza_left'
        elif keyboard.down and char.y + cell0.height < HEIGHT:
            if time.time() - ultimo_tiempo >= velocidad:
                char.y += cell0.height
                ultimo_tiempo = time.time()  # Actualiza el último tiempo
        
        # Manejo del salto
        char_col = int(char.x // cell0.width)  # Columna en la que está el personaje
        char_row = int(char.y // cell0.height)  # Fila en la que está el personaje
        
        # Verificar si hay un tile debajo del personaje para permitir el salto
        if keyboard.space and not en_salto and char_row + 1 < len(my_map) and my_map[char_row + 1][char_col] > 0 and my_map[char_row + 1][char_col] < 19:
            if time.time() - ultimo_salto >= 1.25:
                en_salto = True
                char.y -= cell0.height
                char.y -= cell0.height
                ultimo_segundo_salto = time.time()
                

        # Verifica colisiones
        col_x = int(char.x // cell0.width)  # Columna actual
        col_y = int(char.y // cell0.height)  # Fila actual

        # Si hay colisión, regresa a la posición anterior
        if my_map[col_y][col_x] != -1 and my_map[col_y][col_x] <= 19:
            char.x, char.y = ultimo_x, ultimo_y

        # Control del salto: verificar si el personaje está en el aire
        if en_salto:
            if time.time() - ultimo_tiempo_salto >= 0.5:  # Cambia esto si deseas más tiempo entre saltos
                en_salto = False
                ultimo_tiempo_salto = time.time()  # Resetea el tiempo de salto
                
        # Verificar si el personaje toca un tile con valor -2
        if (0 <= char_row < len(my_map)) and (0 <= char_col < len(my_map[0])):
            if my_map[char_row][char_col] == -2:
                mode = 3  # Cambia a modo Game Over
                
        if time.time() - ultimo_tiempo_temporizador >= 1:
            Tiempo = Tiempo - 1
            ultimo_tiempo_temporizador = time.time()  # Actualiza el último tiempo
            
        if Tiempo < 1:
            mode = 3
        
        if CantidadToppingsActuales >= MaxToppings:
            mode = 3
            
    elif mode == 3 and keyboard.enter:
        for Topping in Toppings:
            Topping.y = random.randint(-1875, -50)  # Asigna una nueva posición Y
            Topping.x = random.randint(35, 1015)   # Asigna una nueva posición X

        CantidadToppingsActuales = 0
        Tiempo = TiempoMax
        mode = 2
        
def on_mouse_down(button, pos):
    global velocidad, VelocidadMejoras, gem_counter, PrecioVelocidad, PrecioTiempo, TiempoMejoras, TiempoMax, MaxToppings, ToppingsMejoras, PrecioToppings 
    
    if mode == 3:
        if BuyVelocidad.collidepoint(pos) and isinstance(PrecioVelocidad, int) and gem_counter >= PrecioVelocidad:
            if VelocidadMejoras == 0:
                Not_UpgradedVelocidad1.image = "upgraded"
                velocidad = velocidad - 0.0625
                VelocidadMejoras = VelocidadMejoras + 1
                gem_counter = gem_counter - PrecioVelocidad
                PrecioVelocidad = PrecioVelocidad + 50
            elif VelocidadMejoras == 1:
                Not_UpgradedVelocidad2.image = "upgraded"
                velocidad = velocidad - 0.0625
                VelocidadMejoras = VelocidadMejoras + 1
                gem_counter = gem_counter - PrecioVelocidad
                PrecioVelocidad = PrecioVelocidad + 50
            elif VelocidadMejoras == 2:
                Not_UpgradedVelocidad3.image = "upgraded"
                velocidad = velocidad - 0.0625
                VelocidadMejoras = VelocidadMejoras + 1
                gem_counter = gem_counter - PrecioVelocidad
                PrecioVelocidad = PrecioVelocidad + 50
            elif VelocidadMejoras == 3:
                Not_UpgradedVelocidad4.image = "upgraded"
                velocidad = velocidad - 0.0625
                VelocidadMejoras = VelocidadMejoras + 1
                gem_counter = gem_counter - PrecioVelocidad
                PrecioVelocidad = "Nivel Maximo"
                
        if BuyTiempo.collidepoint(pos) and isinstance(PrecioTiempo, int) and gem_counter >= PrecioTiempo:
            if TiempoMejoras == 0:
                Not_UpgradedTiempo1.image = "upgraded"
                TiempoMax = TiempoMax + 10
                TiempoMejoras = TiempoMejoras + 1
                gem_counter = gem_counter - PrecioTiempo
                PrecioTiempo = PrecioTiempo + 125
            elif TiempoMejoras == 1:
                Not_UpgradedTiempo2.image = "upgraded"
                TiempoMax = TiempoMax + 10
                TiempoMejoras = TiempoMejoras + 1
                gem_counter = gem_counter - PrecioTiempo
                PrecioTiempo = PrecioTiempo + 150
            elif TiempoMejoras == 2:
                Not_UpgradedTiempo3.image = "upgraded"
                TiempoMax = TiempoMax + 10
                TiempoMejoras = TiempoMejoras + 1
                gem_counter = gem_counter - PrecioTiempo
                PrecioTiempo = PrecioTiempo + 200
            elif TiempoMejoras == 3:
                Not_UpgradedTiempo4.image = "upgraded"
                TiempoMax = TiempoMax + 10
                TiempoMejoras = TiempoMejoras + 1
                gem_counter = gem_counter - PrecioTiempo
                PrecioTiempo = "Nivel Maximo"
            
        if BuyToppings.collidepoint(pos) and isinstance(PrecioToppings, int) and gem_counter >= PrecioToppings:
            if ToppingsMejoras == 0:
                Not_UpgradedToppings1.image = "upgraded"
                MaxToppings = MaxToppings + 1
                ToppingsMejoras = ToppingsMejoras + 1
                gem_counter = gem_counter - PrecioToppings
                PrecioToppings = PrecioToppings + 30
            elif ToppingsMejoras == 1:
                Not_UpgradedToppings2.image = "upgraded"
                MaxToppings = MaxToppings + 1
                ToppingsMejoras = ToppingsMejoras + 1
                gem_counter = gem_counter - PrecioToppings
                PrecioToppings = PrecioToppings + 30
            elif ToppingsMejoras == 2:
                Not_UpgradedToppings3.image = "upgraded"
                MaxToppings = MaxToppings + 1
                ToppingsMejoras = ToppingsMejoras + 1
                gem_counter = gem_counter - PrecioToppings
                PrecioToppings = PrecioToppings + 60
            elif ToppingsMejoras == 3:
                Not_UpgradedToppings4.image = "upgraded"
                MaxToppings = MaxToppings + 2
                ToppingsMejoras = ToppingsMejoras + 1
                gem_counter = gem_counter - PrecioToppings
                PrecioToppings = "Nivel Maximo"

pgzrun.go()