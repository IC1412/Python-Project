import time
import random
from pimoroni import Button
from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY, PEN_P8

display = PicoGraphics(display=DISPLAY_PICO_DISPLAY, pen_type=PEN_P8)
display.set_backlight(1.0)

WIDTH, HEIGHT = display.get_bounds()

BLACK = display.create_pen(0, 0, 0)
YELLOW = display.create_pen(255, 216, 0)
RED = display.create_pen(209, 34, 41)
BLUE = display.create_pen(116, 215, 238)

button_a = Button(12)
button_b = Button(13)
button_x = Button(14)
button_y = Button(15)

player = 6
score = 0

class Cops:
    def __init__(self, x, y, r, dx, dy):
        self.x = x
        self.y = y
        self.r = r
        self.dx = dx
        self.dy = dy
        
class Robber:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.length = 15
        self.thickness = 15

class Money:
    def __init__(self, x, y, r, dx, dy):
        self.x = x
        self.y = y
        self.r = r
        self.dx = dx
        self.dy = dy

cop = Cops(67,120,10,1,1)
Thief = Robber(67, 1)
Treasure = Money(67, 240,10,1,1)

xmax = WIDTH - cop.r
xmin = cop.r
ymax = HEIGHT - cop.r
ymin = cop.r

xMa = WIDTH - Treasure.r
XMi = Treasure.r
yMa = HEIGHT - Treasure.r
yMi = Treasure.r

while player > 0:
    display.set_pen(BLACK)
    display.clear()
    
    if button_a.read():
        if not((Thief.x + Thief.length) >135):
            Thief.x += 4
            print(Thief.x)
    if button_b.read():
        if not((Thief.x - (Thief.length)) <0):
            Thief.x -= 4
            print(Thief.x)
    if button_x.read():
        if not((Thief.y + Thief.thickness) >240):
            Thief.y += 4       
    if button_y.read():
        if not((Thief.y - Thief.thickness) <0):
            Thief.y -= 4
    
    display.set_pen(BLUE)
    display.circle(int(cop.x), int(cop.y), int(cop.r))
    
    display.set_pen(YELLOW)
    display.circle(int(Treasure.x), int(Treasure.y), int(Treasure.r))
    
    display.set_pen(RED)
    display.rectangle(int(Thief.x), int(Thief.y),int(Thief.length),int(Thief.thickness))
    

    if cop.x < xmin or cop.x > xmax:
            cop.dx *= -1

    if cop.y < ymin or cop.y > ymax:
            cop.dy *= -1
    
    cop.x += cop.dx
    cop.y += cop.dy

    if(cop.x == Thief.x or cop.y == Thief.y):
        player -= 1
    
    if Treasure.x < xMa or Treasure.x > xMi:
            Treasure.dx *= -1

    if Treasure.y < yMi or Treasure.y > yMa:
            Treasure.dy *= -1
    
    Treasure.x += Treasure.dx
    Treasure.y += Treasure.dy
    
    if(Treasure.x == Thief.x or Treasure.y == Thief.y):
            Treasure.x = WIDTH/2
            Treasure.y = HEIGHT/2
            Treasure.dx = random.randint(-3,3)
            Treasure.dy = 1
            score += 1
            
    
    display.update()
    time.sleep(0.01)
    
    
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY, rotate = 0)
display.set_pen(BLACK)
display.clear()
display.set_pen(BLUE)
display.set_font("bitmap8")
display.text("Game Over.", int(WIDTH/2), int(HEIGHT/4),scale=3)
display.update()
