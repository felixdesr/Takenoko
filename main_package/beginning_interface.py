from tkinter import *

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPACE_SIZE = 100


def beginning_interface():
    from main_package.main_file import window
    from main_package.main_file import canvas
    title = Label(window, text="Takenoko", font=("Helvetica", 150), background="beige", anchor="center")
    y_title = 200
    title.place(relx=0.5, y=y_title, anchor="center")
    canvas.create_line(500, 320, 1450, 320, fill="black", width=5)

    from main_package.game_interface import game_interface

    def play_button():
        play_btn.destroy()
        settings_btn.destroy()
        title.destroy()
        canvas.delete("all")
        game_interface()

    play_btn = Button(window,
                      text="Play",
                      background="#bcbcbc",
                      activebackground="#999999",
                      font="Helvetica",
                      height=3, width=50,
                      command=play_button)
    play_btn.place(x=700, y=500)

    settings_btn = Button(window,
                          text="Settings",
                          background="#bcbcbc",
                          activebackground="#999999",
                          font="Helvetica",
                          height=3, width=50)
    settings_btn.place(x=700, y=625, )

    canvas.update()
