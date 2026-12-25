from tkinter import *
from plots.create_plot import Plot

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPACE_SIZE = 100
RAPPORT_POLYGON = 0.868686868686868686868686
POLYGON_WIDTH = SPACE_SIZE
POLYGON_HEIGHT = SPACE_SIZE / RAPPORT_POLYGON

plot_pile = ["pink", "yellow", "pink", "green", "yellow", "green"]
draw_plot_btn = Button()
use_irrigation1_btn = Button()
use_irrigation2_btn = Button()
irrigation_channel_btn = Button()
impvmt_enclosure_btn = Button()
impvmt_fertilizer_btn = Button()
impvmt_watershed_btn = Button()
gardener = None
gardener_btn = Button()
panda = None
panda_btn = Button()
pink_bamboo1 = Label()
yellow_bamboo1 = Label()
green_bamboo1 = Label()
pink_bamboo2 = Label()
yellow_bamboo2 = Label()
green_bamboo2 = Label()
weather = Label()
turn_oval = None
get_obj_btn = Button()
obj1_btn1 = Button()
obj1_btn2 = Button()
obj1_btn3 = Button()
obj1_btn4 = Button()
obj1_btn5 = Button()
obj2_btn1 = Button()
obj2_btn2 = Button()
obj2_btn3 = Button()
obj2_btn4 = Button()
obj2_btn5 = Button()
obj1_desc1 = Label()
obj1_desc2 = Label()
obj1_desc3 = Label()
obj1_desc4 = Label()
obj1_desc5 = Label()
obj2_desc1 = Label()
obj2_desc2 = Label()
obj2_desc3 = Label()
obj2_desc4 = Label()
obj2_desc5 = Label()
end_turn = Button()
actual_turn = Label()
roll = Button()

# <project = done>


def game_interface():
    from main_package.main_file import window, canvas
    from plots.choose_plot import choose_plot
    from plots.get_use_irrigation import get_irrigation, use_irrigation1, use_irrigation2
    from plots.get_use_improvement import get_improvement
    from characters.gardener import move_gardener
    from characters.panda import move_panda
    from weather.weather_dice import roll_dice
    from objective_cards.get_use_obj import get_obj, complete_obj
    from weather.actions import turn_rotation
    player1 = Label(window, text="Player 1", font=("Helvetica", 50), background="beige")
    player1.place(x=0, y=0)

    player2 = Label(window, text="Player 2", font=("Helvetica", 50), background="beige", anchor="ne")
    player2.place(x=1665, y=0)

    plot_coordinates = [400, 100]
    for plot_color in plot_pile:
        plot_coordinates[1] = plot_coordinates[1] - 5
        canvas.create_polygon(plot_coordinates[0] - POLYGON_WIDTH / 2,
                              plot_coordinates[1] + POLYGON_WIDTH / 4,
                              plot_coordinates[0], plot_coordinates[1] + POLYGON_HEIGHT / 2,
                              plot_coordinates[0] + POLYGON_WIDTH / 2,
                              plot_coordinates[1] + POLYGON_WIDTH / 4,
                              plot_coordinates[0] + POLYGON_WIDTH / 2,
                              plot_coordinates[1] - POLYGON_WIDTH / 4,
                              plot_coordinates[0], plot_coordinates[1] - POLYGON_HEIGHT / 2,
                              plot_coordinates[0] - POLYGON_WIDTH / 2,
                              plot_coordinates[1] - POLYGON_WIDTH / 4,
                              fill=plot_color)

    global draw_plot_btn
    draw_plot_btn = Button(window,
                           text="Draw a plot",
                           background="#bcbcbc",
                           activebackground="#999999",
                           activeforeground="black",
                           height=1, width=9,
                           command=choose_plot)
    draw_plot_btn.place(x=plot_coordinates[0] - 35,
                        y=plot_coordinates[1] - 10)
    draw_plot_btn["state"] = DISABLED

    initial_channel = [1425, 60]
    canvas.create_line(initial_channel[0], initial_channel[1],
                       initial_channel[0] + 150, initial_channel[1],
                       fill="blue", width=3)
    canvas.create_line(initial_channel[0] - 7, initial_channel[1] + 15,
                       initial_channel[0] + 143, initial_channel[1] - 7,
                       fill="blue", width=3)
    canvas.create_line(initial_channel[0] + 25, initial_channel[1] + 4,
                       initial_channel[0] + 175, initial_channel[1] + 25,
                       fill="blue", width=3)
    canvas.create_line(initial_channel[0] + 3, initial_channel[1] + 15,
                       initial_channel[0] + 153, initial_channel[1] + 11,
                       fill="blue", width=3)
    canvas.create_line(initial_channel[0] - 10, initial_channel[1] - 7,
                       initial_channel[0] + 140, initial_channel[1] + 8,
                       fill="blue", width=3)

    global irrigation_channel_btn
    irrigation_channel_btn = Button(window,
                                    text="Irrigation channel",
                                    background="#bcbcbc",
                                    activebackground="#999999",
                                    activeforeground="black",
                                    height=1, width=15,
                                    command=get_irrigation)
    irrigation_channel_btn.place(x=1445, y=15)
    irrigation_channel_btn["state"] = DISABLED

    irrigation1 = Label(window, text="Irrigation channels", font=("Helvetica", 20), background="beige")
    irrigation1.place(x=0, y=150)

    irrigation2 = Label(window, text="Irrigation channels", font=("Helvetica", 20), background="beige", anchor="ne")
    irrigation2.place(x=1690, y=150)

    canvas.create_rectangle(10, 190, 340, 300)

    global use_irrigation1_btn
    use_irrigation1_btn = Button(window,
                                 text="Use",
                                 background="#bcbcbc",
                                 activebackground="#999999",
                                 activeforeground="black",
                                 height=1, width=4,
                                 command=lambda: use_irrigation1("None"))
    use_irrigation1_btn.place(x=245, y=157)
    use_irrigation1_btn["state"] = DISABLED

    canvas.create_rectangle(1578, 190, 1908, 300)

    global use_irrigation2_btn
    use_irrigation2_btn = Button(window,
                                 text="Use",
                                 background="#bcbcbc",
                                 activebackground="#999999",
                                 activeforeground="black",
                                 height=1, width=4,
                                 command=lambda: use_irrigation2("None"))
    use_irrigation2_btn.place(x=1635, y=157)
    use_irrigation2_btn["state"] = DISABLED

    initial_impvmt = [1395, 880]
    initial_impvmt_get = [1408, 900]
    canvas.create_oval(initial_impvmt[0], initial_impvmt[1],
                       initial_impvmt[0] + 60, initial_impvmt[1] + 60,
                       fill="red")
    canvas.create_oval(initial_impvmt[0] + 70, initial_impvmt[1],
                       initial_impvmt[0] + 130, initial_impvmt[1] + 60,
                       fill="#964B00")
    canvas.create_oval(initial_impvmt[0] + 140, initial_impvmt[1],
                       initial_impvmt[0] + 200, initial_impvmt[1] + 60,
                       fill="blue")

    global impvmt_enclosure_btn
    impvmt_enclosure_btn = Button(window, text="Get",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: get_improvement("enclosure"),
                                  state=DISABLED)
    impvmt_enclosure_btn.place(x=initial_impvmt_get[0], y=initial_impvmt_get[1])

    global impvmt_fertilizer_btn
    impvmt_fertilizer_btn = Button(window, text="Get",
                                   background="#bcbcbc",
                                   activebackground="#999999",
                                   activeforeground="black",
                                   height=1, width=4,
                                   command=lambda: get_improvement("fertilizer"),
                                   state=DISABLED)
    impvmt_fertilizer_btn.place(x=initial_impvmt_get[0] + 70, y=initial_impvmt_get[1])

    global impvmt_watershed_btn
    impvmt_watershed_btn = Button(window, text="Get",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: get_improvement("watershed"),
                                  state=DISABLED)
    impvmt_watershed_btn.place(x=initial_impvmt_get[0] + 140, y=initial_impvmt_get[1])

    improvement1 = Label(window, text="Improvements", font=("Helvetica", 20), background="beige")
    improvement1.place(x=0, y=320)

    improvement2 = Label(window, text="Improvements", font=("Helvetica", 20), background="beige", anchor="ne")
    improvement2.place(x=1740, y=320)

    canvas.create_rectangle(10, 360, 340, 450)

    canvas.create_rectangle(1578, 360, 1908, 450)

    # global gardener
    # gardener = canvas.create_rectangle(945, 485, 965, 500, fill="brown")

    canvas.update()
    Plot("blue", "a1", "None")

    global gardener
    gardener = canvas.create_rectangle(985, 480, 1010, 520, fill="brown")
    global gardener_btn
    gardener_btn = Button(window, text="Move gardener",
                          background="#bcbcbc",
                          activebackground="#999999",
                          activeforeground="black",
                          height=1, width=12,
                          command=lambda: move_gardener("None"))
    gardener_btn.place(x=1300, y=15)
    gardener_btn["state"] = DISABLED

    global panda
    panda = canvas.create_rectangle(920, 480, 945, 520, fill="white")
    global panda_btn
    panda_btn = Button(window, text="Move panda",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=12,
                       command=lambda: move_panda("None"))
    panda_btn.place(x=1300, y=50)
    panda_btn["state"] = DISABLED

    bamboo1 = Label(window, text="Bamboos", font=("Helvetica", 20), background="beige")
    bamboo1.place(x=0, y=470)

    bamboo2 = Label(window, text="Bamboos", font=("Helvetica", 20), background="beige")
    bamboo2.place(x=1797, y=470)
    # x+10 y+7
    canvas.create_rectangle(55, 525, 105, 600, fill="pink", outline="pink")
    canvas.create_oval(50, 580, 110, 610, fill="pink", outline="pink")
    global pink_bamboo1
    pink_bamboo1 = Label(window, text="0", font=("Helvetica", 35), background="pink")
    pink_bamboo1.place(x=65, y=532)

    canvas.create_rectangle(145, 525, 195, 600, fill="yellow", outline="yellow")
    canvas.create_oval(140, 580, 200, 610, fill="yellow", outline="yellow")
    global yellow_bamboo1
    yellow_bamboo1 = Label(window, text="0", font=("Helvetica", 35), background="yellow")
    yellow_bamboo1.place(x=155, y=532)

    canvas.create_rectangle(235, 525, 285, 600, fill="green", outline="green")
    canvas.create_oval(230, 580, 290, 610, fill="green", outline="green")
    global green_bamboo1
    green_bamboo1 = Label(window, text="0", font=("Helvetica", 35), background="green")
    green_bamboo1.place(x=245, y=532)
    #
    canvas.create_rectangle(1635, 525, 1685, 600, fill="pink", outline="pink")
    canvas.create_oval(1630, 580, 1690, 610, fill="pink", outline="pink")
    global pink_bamboo2
    pink_bamboo2 = Label(window, text="0", font=("Helvetica", 35), background="pink")
    pink_bamboo2.place(x=1645, y=532)

    canvas.create_rectangle(1725, 525, 1775, 600, fill="yellow", outline="yellow")
    canvas.create_oval(1720, 580, 1780, 610, fill="yellow", outline="yellow")
    global yellow_bamboo2
    yellow_bamboo2 = Label(window, text="0", font=("Helvetica", 35), background="yellow")
    yellow_bamboo2.place(x=1735, y=532)

    canvas.create_rectangle(1815, 525, 1865, 600, fill="green", outline="green")
    canvas.create_oval(1810, 580, 1870, 610, fill="green", outline="green")
    global green_bamboo2
    green_bamboo2 = Label(window, text="0", font=("Helvetica", 35), background="green")
    green_bamboo2.place(x=1825, y=532)

    canvas.create_rectangle(1465, 105, 1535, 175, fill="#e8be70", outline="black")
    canvas.create_polygon(1535, 175, 1545, 170, 1545, 100, 1535, 105, fill="#e8be70", outline="black")
    canvas.create_polygon(1465, 105, 1470, 100, 1545, 100, 1535, 105, fill="#e8be70", outline="black")
    global weather
    weather = Label(window, text="Dice", font=("Helvetica", 20), background="#e8be70")
    weather.place(x=1470, y=120)
    global roll
    roll = Button(window, text="Roll", background="#bcbcbc", activebackground="#999999",
                  activeforeground="black", height=1, width=5, command=lambda: roll_dice("None"))
    roll.place(x=1480, y=180)

    global turn_oval
    turn_oval = canvas.create_oval(260, 30, 275, 45, fill="gold")

    obj1 = Label(window, text="Objectives", font=("Helvetica", 20), background="beige")
    obj1.place(x=0, y=630)

    canvas.create_rectangle(20, 675, 100, 790)
    global obj1_btn1
    obj1_btn1 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(1, "None"))
    obj1_btn1.place(x=27, y=760)
    canvas.create_rectangle(130, 675, 210, 790)
    global obj1_btn2
    obj1_btn2 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(2, "None"))
    obj1_btn2.place(x=137, y=760)
    canvas.create_rectangle(240, 675, 320, 790)
    global obj1_btn3
    obj1_btn3 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(3, "None"))
    obj1_btn3.place(x=247, y=760)
    canvas.create_rectangle(75, 820, 155, 935)
    global obj1_btn4
    obj1_btn4 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(4, "None"))
    obj1_btn4.place(x=82, y=905)
    canvas.create_rectangle(185, 820, 265, 935)
    global obj1_btn5
    obj1_btn5 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(5, "None"))
    obj1_btn5.place(x=192, y=905)

    obj2 = Label(window, text="Objectives", font=("Helvetica", 20), background="beige")
    obj2.place(x=1783, y=630)

    canvas.create_rectangle(1600, 675, 1680, 790)
    global obj2_btn1
    obj2_btn1 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(1, "None"))
    obj2_btn1.place(x=1607, y=760)
    obj2_btn1["state"] = DISABLED
    canvas.create_rectangle(1710, 675, 1790, 790)
    global obj2_btn2
    obj2_btn2 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(2, "None"))
    obj2_btn2.place(x=1717, y=760)
    obj2_btn2["state"] = DISABLED
    canvas.create_rectangle(1820, 675, 1900, 790)
    global obj2_btn3
    obj2_btn3 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(3, "None"))
    obj2_btn3.place(x=1827, y=760)
    obj2_btn3["state"] = DISABLED
    canvas.create_rectangle(1655, 820, 1735, 935)
    global obj2_btn4
    obj2_btn4 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(4, "None"))
    obj2_btn4.place(x=1662, y=905)
    obj2_btn4["state"] = DISABLED
    canvas.create_rectangle(1765, 820, 1845, 935)
    global obj2_btn5
    obj2_btn5 = Button(window,
                       text="complete",
                       background="#bcbcbc",
                       activebackground="#999999",
                       activeforeground="black",
                       height=1, width=8,
                       command=lambda: complete_obj(5, "None"))
    obj2_btn5.place(x=1772, y=905)
    obj2_btn5["state"] = DISABLED

    global get_obj_btn
    get_obj_btn = Button(window,
                         text="Objective",
                         background="#bcbcbc",
                         activebackground="#999999",
                         activeforeground="black",
                         height=1, width=9,
                         command=get_obj)
    get_obj_btn.place(x=365, y=175)
    get_obj_btn["state"] = DISABLED

    global obj1_desc1
    obj1_desc1 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj1_desc1.place(x=21, y=700)
    global obj1_desc2
    obj1_desc2 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj1_desc2.place(x=131, y=700)
    global obj1_desc3
    obj1_desc3 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj1_desc3.place(x=241, y=700)
    global obj1_desc4
    obj1_desc4 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj1_desc4.place(x=76, y=845)
    global obj1_desc5
    obj1_desc5 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj1_desc5.place(x=186, y=845)

    global obj2_desc1
    obj2_desc1 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj2_desc1.place(x=1601, y=700)
    global obj2_desc2
    obj2_desc2 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj2_desc2.place(x=1711, y=700)
    global obj2_desc3
    obj2_desc3 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj2_desc3.place(x=1821, y=700)
    global obj2_desc4
    obj2_desc4 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj2_desc4.place(x=1656, y=845)
    global obj2_desc5
    obj2_desc5 = Label(window, text="", font=("Helvetica", 7, "bold"),
                       background="beige", justify="left")
    obj2_desc5.place(x=1766, y=845)

    global end_turn
    end_turn = Button(window,
                      text="End turn",
                      background="#bcbcbc",
                      activebackground="#999999",
                      activeforeground="black",
                      height=1, width=9,
                      anchor="center",
                      command=lambda: turn_rotation("None"))
    end_turn.place(relx=0.5, y=16, anchor="center")
    end_turn["state"] = DISABLED

    turn_label = Label(window, text="Turn:", font=("Helvetica", 15),
                       background="beige", anchor="center")
    turn_label.place(relx=0.5, y=945, anchor="center")
    global actual_turn
    actual_turn = Label(window, text="1", font=("Helvetica", 15),
                        background="beige")
    actual_turn.place(x=988, y=931)
