from tkinter import *
# from weather.actions import turn

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPACE_SIZE = 100
RAPPORT_POLYGON = 0.868686868686868686868686
POLYGON_WIDTH = SPACE_SIZE
POLYGON_HEIGHT = SPACE_SIZE / RAPPORT_POLYGON
INITIAL_X = GAME_WIDTH / 2
INITIAL_Y = GAME_HEIGHT / 2
RAPPORT_HEIGHT_BTW_POLYGONS = 0.8466666666666666666
HEIGHT_BTW_POLYGONS = SPACE_SIZE * RAPPORT_HEIGHT_BTW_POLYGONS

first_impvmt_coords1 = [33, 370]
first_impvmt_coords2 = [1601, 370]
impvmt_created1 = []
impvmt_created2 = []
impvmt_btns1 = []
impvmt_btns2 = []
impvmt_color = ""

impvmt_possible = ["enclosure", "enclosure", "enclosure",
                   "fertilizer", "fertilizer", "fertilizer",
                   "watershed", "watershed", "watershed", ]


def get_improvement(impvmt_choice):
    from main_package.main_file import canvas, window
    from main_package.game_interface import (impvmt_enclosure_btn, impvmt_fertilizer_btn, impvmt_watershed_btn,
                                             actual_turn)
    from weather.actions import turn_rotation

    turn = int(actual_turn["text"])

    global impvmt_color
    if turn == 1:
        if impvmt_choice == "enclosure":
            impvmt_color = "red"
        elif impvmt_choice == "fertilizer":
            impvmt_color = "#964B00"
        elif impvmt_choice == "watershed":
            impvmt_color = "blue"

        global impvmt_created1
        global impvmt_btns1

        if len(impvmt_created1) == 0 or "temporary" in impvmt_created1 and impvmt_created1.index("temporary") == 0:
            impvmt11_coords = [first_impvmt_coords1[0], first_impvmt_coords1[1]]
            improvement11 = canvas.create_oval(first_impvmt_coords1[0], first_impvmt_coords1[1],
                                               first_impvmt_coords1[0] + 40, first_impvmt_coords1[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created1) >= 1 and impvmt_created1[0] == "temporary":
                impvmt_created1.remove("temporary")
            impvmt_created1.insert(0, improvement11)
            impvmt11_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement1(impvmt_choice, "None", improvement11))
            impvmt11_btn.place(x=impvmt11_coords[0] + 1, y=impvmt11_coords[1] + 45)
            if "temp_btn" in impvmt_btns1 and "temp_btn" == impvmt_btns1[0]:
                del impvmt_btns1[0]
            impvmt_btns1.insert(0, impvmt11_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created1) == 1 or "temporary" in impvmt_created1 and impvmt_created1.index("temporary") == 1:
            impvmt12_coords = [first_impvmt_coords1[0] + 60, first_impvmt_coords1[1]]
            improvement12 = canvas.create_oval(first_impvmt_coords1[0] + 60, first_impvmt_coords1[1],
                                               first_impvmt_coords1[0] + 100, first_impvmt_coords1[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created1) >= 2 and impvmt_created1[1] == "temporary":
                impvmt_created1.remove("temporary")
            impvmt_created1.insert(1, improvement12)
            impvmt12_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement1(impvmt_choice, "None", improvement12))
            impvmt12_btn.place(x=impvmt12_coords[0] + 1, y=impvmt12_coords[1] + 45)
            if "temp_btn" in impvmt_btns1 and "temp_btn" == impvmt_btns1[1]:
                del impvmt_btns1[1]
            impvmt_btns1.insert(1, impvmt12_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created1) == 2 or "temporary" in impvmt_created1 and impvmt_created1.index("temporary") == 2:
            impvmt13_coords = [first_impvmt_coords1[0] + 120, first_impvmt_coords1[1]]
            improvement13 = canvas.create_oval(first_impvmt_coords1[0] + 120, first_impvmt_coords1[1],
                                               first_impvmt_coords1[0] + 160, first_impvmt_coords1[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created1) >= 3 and impvmt_created1[2] == "temporary":
                impvmt_created1.remove("temporary")
            impvmt_created1.insert(2, improvement13)
            impvmt13_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement1(impvmt_choice, "None", improvement13))
            impvmt13_btn.place(x=impvmt13_coords[0] + 1, y=impvmt13_coords[1] + 45)
            if "temp_btn" in impvmt_btns1 and "temp_btn" == impvmt_btns1[2]:
                del impvmt_btns1[2]
            impvmt_btns1.insert(2, impvmt13_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created1) == 3 or "temporary" in impvmt_created1 and impvmt_created1.index("temporary") == 3:
            impvmt14_coords = [first_impvmt_coords1[0] + 180, first_impvmt_coords1[1]]
            improvement14 = canvas.create_oval(first_impvmt_coords1[0] + 180, first_impvmt_coords1[1],
                                               first_impvmt_coords1[0] + 220, first_impvmt_coords1[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created1) >= 4 and impvmt_created1[3] == "temporary":
                impvmt_created1.remove("temporary")
            impvmt_created1.insert(3, improvement14)
            impvmt14_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement1(impvmt_choice, "None", improvement14))
            impvmt14_btn.place(x=impvmt14_coords[0] + 1, y=impvmt14_coords[1] + 45)
            if "temp_btn" in impvmt_btns1 and "temp_btn" == impvmt_btns1[3]:
                del impvmt_btns1[3]
            impvmt_btns1.insert(3, impvmt14_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created1) == 4 or "temporary" in impvmt_created1 and impvmt_created1.index("temporary") == 4:
            impvmt15_coords = [first_impvmt_coords1[0] + 240, first_impvmt_coords1[1]]
            improvement15 = canvas.create_oval(first_impvmt_coords1[0] + 240, first_impvmt_coords1[1],
                                               first_impvmt_coords1[0] + 280, first_impvmt_coords1[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created1) >= 5 and impvmt_created1[4] == "temporary":
                impvmt_created1.remove("temporary")
            impvmt_created1.insert(4, improvement15)
            impvmt15_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement1(impvmt_choice, "None", improvement15))
            impvmt15_btn.place(x=impvmt15_coords[0] + 1, y=impvmt15_coords[1] + 45)
            if "temp_btn" in impvmt_btns1 and "temp_btn" == impvmt_btns1[4]:
                del impvmt_btns1[4]
            impvmt_btns1.insert(4, impvmt15_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created1) == 5:
            print("You can't have more than 5 improvements")

    elif turn == 2:
        if impvmt_choice == "enclosure":
            impvmt_color = "red"
        elif impvmt_choice == "fertilizer":
            impvmt_color = "#964B00"
        elif impvmt_choice == "watershed":
            impvmt_color = "blue"

        global impvmt_created2
        global impvmt_btns2

        if len(impvmt_created2) == 0 or "temporary" in impvmt_created2 and impvmt_created2.index("temporary") == 0:
            impvmt21_coords = [first_impvmt_coords2[0], first_impvmt_coords2[1]]
            improvement21 = canvas.create_oval(first_impvmt_coords2[0], first_impvmt_coords2[1],
                                               first_impvmt_coords2[0] + 40, first_impvmt_coords2[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created2) >= 1 and impvmt_created2[0] == "temporary":
                impvmt_created2.remove("temporary")
            impvmt_created2.insert(0, improvement21)
            impvmt21_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement2(impvmt_choice, "None", improvement21))
            impvmt21_btn.place(x=impvmt21_coords[0] + 1, y=impvmt21_coords[1] + 45)
            if "temp_btn" in impvmt_btns2 and "temp_btn" == impvmt_btns2[0]:
                del impvmt_btns2[0]
            impvmt_btns2.insert(0, impvmt21_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created2) == 1 or "temporary" in impvmt_created2 and impvmt_created2.index("temporary") == 1:
            impvmt22_coords = [first_impvmt_coords2[0] + 60, first_impvmt_coords2[1]]
            improvement22 = canvas.create_oval(first_impvmt_coords2[0] + 60, first_impvmt_coords2[1],
                                               first_impvmt_coords2[0] + 100, first_impvmt_coords2[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created2) >= 2 and impvmt_created2[1] == "temporary":
                impvmt_created2.remove("temporary")
            impvmt_created2.insert(1, improvement22)
            impvmt22_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement2(impvmt_choice, "None", improvement22))
            impvmt22_btn.place(x=impvmt22_coords[0] + 1, y=impvmt22_coords[1] + 45)
            if "temp_btn" in impvmt_btns2 and "temp_btn" == impvmt_btns2[1]:
                del impvmt_btns2[1]
            impvmt_btns2.insert(1, impvmt22_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created2) == 2 or "temporary" in impvmt_created2 and impvmt_created2.index("temporary") == 2:
            impvmt23_coords = [first_impvmt_coords2[0] + 120, first_impvmt_coords2[1]]
            improvement23 = canvas.create_oval(first_impvmt_coords2[0] + 120, first_impvmt_coords2[1],
                                               first_impvmt_coords2[0] + 160, first_impvmt_coords2[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created2) >= 3 and impvmt_created2[2] == "temporary":
                impvmt_created2.remove("temporary")
            impvmt_created2.insert(2, improvement23)
            impvmt23_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement2(impvmt_choice, "None", improvement23))
            impvmt23_btn.place(x=impvmt23_coords[0] + 1, y=impvmt23_coords[1] + 45)
            if "temp_btn" in impvmt_btns2 and "temp_btn" == impvmt_btns2[2]:
                del impvmt_btns2[2]
            impvmt_btns2.insert(2, impvmt23_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created2) == 3 or "temporary" in impvmt_created2 and impvmt_created2.index("temporary") == 3:
            impvmt24_coords = [first_impvmt_coords2[0] + 180, first_impvmt_coords2[1]]
            improvement24 = canvas.create_oval(first_impvmt_coords2[0] + 180, first_impvmt_coords2[1],
                                               first_impvmt_coords2[0] + 220, first_impvmt_coords2[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created2) >= 4 and impvmt_created2[3] == "temporary":
                impvmt_created2.remove("temporary")
            impvmt_created2.insert(3, improvement24)
            impvmt24_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement2(impvmt_choice, "None", improvement24))
            impvmt24_btn.place(x=impvmt24_coords[0] + 1, y=impvmt24_coords[1] + 45)
            if "temp_btn" in impvmt_btns2 and "temp_btn" == impvmt_btns2[3]:
                del impvmt_btns2[3]
            impvmt_btns2.insert(3, impvmt24_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created2) == 4 or "temporary" in impvmt_created2 and impvmt_created2.index("temporary") == 4:
            impvmt25_coords = [first_impvmt_coords2[0] + 240, first_impvmt_coords2[1]]
            improvement25 = canvas.create_oval(first_impvmt_coords2[0] + 240, first_impvmt_coords2[1],
                                               first_impvmt_coords2[0] + 280, first_impvmt_coords2[1] + 40,
                                               fill=impvmt_color)
            if len(impvmt_created2) >= 5 and impvmt_created2[4] == "temporary":
                impvmt_created2.remove("temporary")
            impvmt_created2.insert(4, improvement25)
            impvmt25_btn = Button(window,
                                  text="use",
                                  background="#bcbcbc",
                                  activebackground="#999999",
                                  activeforeground="black",
                                  height=1, width=4,
                                  command=lambda: use_improvement2(impvmt_choice, "None", improvement25))
            impvmt25_btn.place(x=impvmt25_coords[0] + 1, y=impvmt25_coords[1] + 45)
            if "temp_btn" in impvmt_btns2 and "temp_btn" == impvmt_btns2[4]:
                del impvmt_btns2[4]
            impvmt_btns2.insert(4, impvmt25_btn)
            print(f"Player 1 has received a/an {impvmt_choice} improvement!")
            turn_rotation("impvmt")
        elif len(impvmt_created2) == 5:
            print("You can't have more than 5 improvements")

    impvmt_possible.remove(impvmt_choice)
    if "enclosure" not in impvmt_possible:
        impvmt_enclosure_btn["state"] = DISABLED

    if "fertilizer" not in impvmt_possible:
        impvmt_fertilizer_btn["state"] = DISABLED

    if "watershed" not in impvmt_possible:
        impvmt_watershed_btn["state"] = DISABLED


impvmt_use1 = "disabled"
temporary_impvmt1 = []
used_btn1 = ""
position1 = ""


def use_improvement1(impvmt_chosen, impvmt_plot, oval):
    from plots.create_plot import plots_created
    from plots.improvements import improvements, Improvement, impvmt_created
    global impvmt_use1
    impvmt_use1 = "active"
    if impvmt_chosen in improvements:
        temporary_impvmt1.append(impvmt_chosen)

    if oval != "None":
        global used_btn1
        global position1
        position1 = impvmt_created1.index(oval)
        used_btn1 = impvmt_btns1[position1]

    def impvmt_chosen(chosen_plot):
        from main_package.main_file import canvas
        impvmt_type = temporary_impvmt1[-1]
        Improvement(impvmt_type, chosen_plot)
        used_btn1.destroy()
        del impvmt_btns1[position1]
        impvmt_btns1.insert(position1, "temp_btn")
        canvas.delete(impvmt_created1[position1])
        impvmt_created1.remove(impvmt_created1[position1])
        impvmt_created1.insert(position1, "temporary")
        global impvmt_use1
        impvmt_use1 = "disabled"
        impvmt_created.append(chosen_plot)

    if impvmt_plot in plots_created:
        impvmt_chosen(impvmt_plot)


impvmt_use2 = "disabled"
temporary_impvmt2 = []
used_btn2 = ""
position2 = ""


def use_improvement2(impvmt_chosen, impvmt_plot, oval):
    from plots.create_plot import plots_created
    from plots.improvements import improvements, Improvement, impvmt_created
    # print(f"yes_sir {impvmt_chosen}")
    global impvmt_use2
    impvmt_use2 = "active"
    if impvmt_chosen in improvements:
        temporary_impvmt2.append(impvmt_chosen)

    if oval != "None":
        global used_btn2
        global position2
        position2 = impvmt_created2.index(oval)
        used_btn2 = impvmt_btns2[position2]

    def impvmt_chosen(chosen_plot):
        from main_package.main_file import canvas
        impvmt_type = temporary_impvmt2[-1]
        Improvement(impvmt_type, chosen_plot)
        used_btn2.destroy()
        del impvmt_btns2[position2]
        impvmt_btns2.insert(position2, "temp_btn")
        canvas.delete(impvmt_created2[position2])
        impvmt_created2.remove(impvmt_created2[position2])
        impvmt_created2.insert(position2, "temporary")
        global impvmt_use2
        impvmt_use2 = "disabled"
        impvmt_created.append(chosen_plot)

    if impvmt_plot in plots_created:
        impvmt_chosen(impvmt_plot)
