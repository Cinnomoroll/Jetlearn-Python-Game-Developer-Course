import pgzrun
import ctypes
try:
    ctypes.windll.chcore.SetProcessDpiAwareness(1)
except:
    ctypes.windll.user32.SetProcessDPIAware()
WIDTH=800
HEIGHT=550
SCALE_X=WIDTH/1000
def X(value):
    return int(value*SCALE_X)
MAGENTA=(255,0,255)
CYAN=(0,255,255)
WHITE=(255,255,255)
BLACK=(0,0,0)
def draw_rectangle(x, y, width, height, color):
    screen.draw.line((X(x), y), (X(x + width), y), color)
    screen.draw.line((X(x), y), (X(x), y + height), color)
    screen.draw.line((X(x + width), y), (X(x + width), y + height), color)
    screen.draw.line((X(x), y + height), (X(x + width), y + height), color)