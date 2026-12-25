from tkinter import *
from main_package.beginning_interface import beginning_interface

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPEED = 50
SPACE_SIZE = 100
BACKGROUND_COLOR = "beige"
INITIAL_PLOT_COLOR = "cyan"
RAPPORT_POLYGON = 0.868686868686868686868686
POLYGON_WIDTH = SPACE_SIZE
POLYGON_HEIGHT = SPACE_SIZE / RAPPORT_POLYGON
INITIAL_X = GAME_WIDTH / 2
INITIAL_Y = GAME_HEIGHT / 2
RAPPORT_HEIGHT_BTW_POLYGONS = 0.8466666666666666666
HEIGHT_BTW_POLYGONS = SPACE_SIZE * RAPPORT_HEIGHT_BTW_POLYGONS


window = Tk()
window.title("Takenoko")
window.resizable(False, False)


canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

beginning_interface()

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width/2) - (window_width/2))
y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.mainloop()
