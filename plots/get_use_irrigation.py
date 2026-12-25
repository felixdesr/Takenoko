from tkinter import *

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

first_irrigation_coords1 = [25, 205]
first_irrigation_coords2 = [1593, 205]
irrigation_created1 = []
irrigation_created2 = []


def get_irrigation():
    from main_package.main_file import canvas
    from main_package.game_interface import use_irrigation1_btn, use_irrigation2_btn
    from weather.actions import turn_rotation

    from main_package.game_interface import actual_turn

    turn = int(actual_turn["text"])

    if turn == 1:
        global irrigation_created1
        if len(irrigation_created1) == 0:
            irrigation11 = canvas.create_line(first_irrigation_coords1[0], first_irrigation_coords1[1],
                                              first_irrigation_coords1[0] + 135, first_irrigation_coords1[1],
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation11)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 1:
            irrigation12 = canvas.create_line(first_irrigation_coords1[0], first_irrigation_coords1[1] + 25,
                                              first_irrigation_coords1[0] + 135, first_irrigation_coords1[1] + 25,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation12)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 2:
            irrigation13 = canvas.create_line(first_irrigation_coords1[0], first_irrigation_coords1[1] + 50,
                                              first_irrigation_coords1[0] + 135, first_irrigation_coords1[1] + 50,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation13)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 3:
            irrigation14 = canvas.create_line(first_irrigation_coords1[0], first_irrigation_coords1[1] + 75,
                                              first_irrigation_coords1[0] + 135, first_irrigation_coords1[1] + 75,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation14)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 4:
            irrigation15 = canvas.create_line(first_irrigation_coords1[0] + 165, first_irrigation_coords1[1],
                                              first_irrigation_coords1[0] + 300, first_irrigation_coords1[1],
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation15)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 5:
            irrigation16 = canvas.create_line(first_irrigation_coords1[0] + 165, first_irrigation_coords1[1] + 25,
                                              first_irrigation_coords1[0] + 300, first_irrigation_coords1[1] + 25,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation16)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 6:
            irrigation17 = canvas.create_line(first_irrigation_coords1[0] + 165, first_irrigation_coords1[1] + 50,
                                              first_irrigation_coords1[0] + 300, first_irrigation_coords1[1] + 50,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation17)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 7:
            irrigation18 = canvas.create_line(first_irrigation_coords1[0] + 165, first_irrigation_coords1[1] + 75,
                                              first_irrigation_coords1[0] + 300, first_irrigation_coords1[1] + 75,
                                              fill="blue", width=3)
            irrigation_created1.append(irrigation18)
            print("Player 1 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created1) == 8:
            print("You can't have more than 8 irrigation channels")

        if len(irrigation_created1) >= 1:
            use_irrigation1_btn["state"] = ACTIVE

    elif turn == 2:
        global irrigation_created2
        if len(irrigation_created2) == 0:
            irrigation21 = canvas.create_line(first_irrigation_coords2[0], first_irrigation_coords2[1],
                                              first_irrigation_coords2[0] + 135, first_irrigation_coords2[1],
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation21)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 1:
            irrigation22 = canvas.create_line(first_irrigation_coords2[0], first_irrigation_coords2[1] + 25,
                                              first_irrigation_coords2[0] + 135, first_irrigation_coords2[1] + 25,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation22)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 2:
            irrigation23 = canvas.create_line(first_irrigation_coords2[0], first_irrigation_coords2[1] + 50,
                                              first_irrigation_coords2[0] + 135, first_irrigation_coords2[1] + 50,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation23)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 3:
            irrigation24 = canvas.create_line(first_irrigation_coords2[0], first_irrigation_coords2[1] + 75,
                                              first_irrigation_coords2[0] + 135, first_irrigation_coords2[1] + 75,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation24)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 4:
            irrigation25 = canvas.create_line(first_irrigation_coords2[0] + 165, first_irrigation_coords2[1],
                                              first_irrigation_coords2[0] + 300, first_irrigation_coords2[1],
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation25)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 5:
            irrigation26 = canvas.create_line(first_irrigation_coords2[0] + 165, first_irrigation_coords2[1] + 25,
                                              first_irrigation_coords2[0] + 300, first_irrigation_coords2[1] + 25,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation26)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 6:
            irrigation27 = canvas.create_line(first_irrigation_coords2[0] + 165, first_irrigation_coords2[1] + 50,
                                              first_irrigation_coords2[0] + 300, first_irrigation_coords2[1] + 50,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation27)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 7:
            irrigation28 = canvas.create_line(first_irrigation_coords2[0] + 165, first_irrigation_coords2[1] + 75,
                                              first_irrigation_coords2[0] + 300, first_irrigation_coords2[1] + 75,
                                              fill="blue", width=3)
            irrigation_created2.append(irrigation28)
            print("Player 2 has received 1 irrigation channel")
            turn_rotation("irrig_channel")
        elif len(irrigation_created2) == 8:
            print("You can't have more than 8 irrigation channels")

        if len(irrigation_created2) >= 1:
            use_irrigation2_btn["state"] = ACTIVE


irrig_plots = []
irrig1_use = "disabled"
irrig2_use = "disabled"
irrig_help = Label()

initial_possible_irrig = [("b1", "b2"), ("b2", "b3"), ("b3", "b4"), ("b4", "b5"), ("b5", "b6"), ("b6", "b1")]

adj_possible_irrig = []

irrig_created = []


def use_irrigation1(irrig_choice):
    from plots.create_plot import plots_created
    from main_package.game_interface import draw_plot_btn, irrigation_channel_btn

    draw_plot_btn["state"] = DISABLED
    irrigation_channel_btn["state"] = DISABLED

    if irrig_choice == "None":
        from main_package.main_file import window
        from plots.irrigation import IrrigationChannel
        global irrig_help
        irrig_help = Label(window, text="Select 2 existing plots", font=("Helvetica", 25),
                           background="beige", anchor="center")
        y_irrig_help = 52
        irrig_help.place(relx=0.5, y=y_irrig_help, anchor="center")
        global irrig1_use
        irrig1_use = "active"

    def irrig1_chosen(irrig1_choice):
        from plots.irrigation import IrrigationChannel
        from main_package.game_interface import use_irrigation1_btn
        from plots.create_plot import every_adjacent_plots
        if len(irrigation_created1) >= 1:
            true = True
            while true:
                if irrig1_choice == "a1":
                    true = False

                elif irrig1_choice != "a1" and irrig1_choice in plots_created and len(irrig_plots) == 0:
                    irrig_plots.append(irrig1_choice)
                    true = False

                elif irrig1_choice != "a1" and irrig1_choice in plots_created and len(irrig_plots) == 1:
                    irrig_plots.append(irrig1_choice)

                    if (tuple([irrig_plots[0], irrig_plots[1]]) in initial_possible_irrig or
                            tuple([irrig_plots[1], irrig_plots[0]]) in initial_possible_irrig):
                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                        try:
                            from main_package.main_file import canvas
                            canvas.delete(irrigation_created1[-1])
                            irrigation_created1.remove(irrigation_created1[-1])
                            if len(irrigation_created1) < 1:
                                use_irrigation1_btn["state"] = DISABLED
                        except IndexError:
                            print("It is not your turn! (turn = Player 2)")
                        global irrig1_use
                        irrig1_use = "disabled"
                        irrig_plots.clear()
                        true = False

                    else:
                        for irrig_c in irrig_created:
                            if irrig_plots[0] == irrig_plots[1]:
                                irrig_plots.clear()
                                break
                            elif len(irrig_plots) == 2:
                                if (irrig_plots[0] in every_adjacent_plots.get(irrig_c[0]) and
                                        irrig_plots[0] in every_adjacent_plots.get(irrig_c[1])):
                                    if irrig_plots[1] == irrig_c[0] or irrig_plots[1] == irrig_c[1]:
                                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                        try:
                                            from main_package.main_file import canvas
                                            canvas.delete(irrigation_created1[-1])
                                            irrigation_created1.remove(irrigation_created1[-1])
                                            if len(irrigation_created1) < 1:
                                                use_irrigation1_btn["state"] = DISABLED
                                        except IndexError:
                                            print("It is not your turn! (turn = Player 2)")
                                        # global irrig1_use
                                        irrig1_use = "disabled"
                                        irrig_plots.clear()
                                        true = False
                                        break
                                    elif irrig_c == irrig_created[-1]:
                                        irrig_plots.clear()
                                        break

                                elif (irrig_plots[1] in every_adjacent_plots.get(irrig_c[1]) and
                                      irrig_plots[1] in every_adjacent_plots.get(irrig_c[0])):
                                    if irrig_plots[0] == irrig_c[1] or irrig_plots[0] == irrig_c[0]:
                                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                        try:
                                            from main_package.main_file import canvas
                                            canvas.delete(irrigation_created1[-1])
                                            irrigation_created1.remove(irrigation_created1[-1])
                                            if len(irrigation_created1) < 1:
                                                use_irrigation1_btn["state"] = DISABLED
                                        except IndexError:
                                            print("It is not your turn! (turn = Player 2)")
                                        # global irrig1_use
                                        irrig1_use = "disabled"
                                        irrig_plots.clear()
                                        true = False
                                        break
                                    elif irrig_c == irrig_created[-1]:
                                        irrig_plots.clear()
                                        break

                                elif (irrig_plots[0] == irrig_c[0] and
                                      irrig_plots[1] in every_adjacent_plots.get(irrig_c[1])):
                                    irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                    IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                    try:
                                        from main_package.main_file import canvas
                                        canvas.delete(irrigation_created1[-1])
                                        irrigation_created1.remove(irrigation_created1[-1])
                                        if len(irrigation_created1) < 1:
                                            use_irrigation1_btn["state"] = DISABLED
                                    except IndexError:
                                        print("It is not your turn! (turn = Player 2)")
                                    # global irrig1_use
                                    irrig1_use = "disabled"
                                    irrig_plots.clear()
                                    true = False
                                    break

                                elif (irrig_plots[1] == irrig_c[1] and
                                      irrig_plots[0] in every_adjacent_plots.get(irrig_c[0])):
                                    irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                    IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                    try:
                                        from main_package.main_file import canvas
                                        canvas.delete(irrigation_created1[-1])
                                        irrigation_created1.remove(irrigation_created1[-1])
                                        if len(irrigation_created1) < 1:
                                            use_irrigation1_btn["state"] = DISABLED
                                    except IndexError:
                                        print("It is not your turn! (turn = Player 2)")
                                    # global irrig1_use
                                    irrig1_use = "disabled"
                                    irrig_plots.clear()
                                    true = False
                                    break
                                elif irrig_c == irrig_created[-1]:
                                    irrig_plots.clear()
                                    break
                            elif len(irrig_plots) == 1:
                                irrig_plots.clear()
                                break

                else:
                    print("These plots cannot be irrigated!")
                    irrig_plots.clear()
                    break

    if irrig_choice in plots_created:
        irrig1_chosen(irrig_choice)


def use_irrigation2(irrig_choice):
    from plots.create_plot import plots_created
    from main_package.game_interface import draw_plot_btn, irrigation_channel_btn

    draw_plot_btn["state"] = DISABLED
    irrigation_channel_btn["state"] = DISABLED

    if irrig_choice == "None":
        from main_package.main_file import window
        from plots.irrigation import IrrigationChannel
        global irrig_help
        irrig_help = Label(window, text="Select 2 existing plots", font=("Helvetica", 25),
                           background="beige", anchor="center")
        y_irrig_help = 45
        irrig_help.place(relx=0.5, y=y_irrig_help, anchor="center")
        global irrig2_use
        irrig2_use = "active"

    def irrig2_chosen(irrig1_choice):
        from plots.irrigation import IrrigationChannel
        from main_package.game_interface import use_irrigation2_btn
        from plots.create_plot import every_adjacent_plots
        if len(irrigation_created2) >= 1:

            true = True
            while true:
                # print("u in while loop")
                if irrig1_choice == "a1":
                    true = False

                elif irrig1_choice != "a1" and irrig1_choice in plots_created and len(irrig_plots) == 0:
                    irrig_plots.append(irrig1_choice)
                    true = False

                elif irrig1_choice != "a1" and irrig1_choice in plots_created and len(irrig_plots) == 1:
                    irrig_plots.append(irrig1_choice)

                    if (tuple([irrig_plots[0], irrig_plots[1]]) in initial_possible_irrig or
                            tuple([irrig_plots[1], irrig_plots[0]]) in initial_possible_irrig):
                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                        try:
                            from main_package.main_file import canvas
                            canvas.delete(irrigation_created2[-1])
                            irrigation_created2.remove(irrigation_created2[-1])
                            if len(irrigation_created2) < 1:
                                use_irrigation2_btn["state"] = DISABLED
                        except IndexError:
                            print("It is not your turn! (turn = Player 2")
                        global irrig2_use
                        irrig2_use = "disabled"
                        irrig_plots.clear()
                        true = False

                    else:
                        for irrig_c in irrig_created:
                            if irrig_plots[0] == irrig_plots[1]:
                                irrig_plots.clear()
                                break
                            elif len(irrig_plots) == 2:
                                if irrig_plots[0] in every_adjacent_plots.get(irrig_c[0]) and irrig_plots[
                                    0] in every_adjacent_plots.get(
                                        irrig_c[1]):
                                    if irrig_plots[1] == irrig_c[0] or irrig_plots[1] == irrig_c[1]:
                                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                        try:
                                            from main_package.main_file import canvas
                                            canvas.delete(irrigation_created2[-1])
                                            irrigation_created2.remove(irrigation_created2[-1])
                                            if len(irrigation_created2) < 1:
                                                use_irrigation2_btn["state"] = DISABLED
                                        except IndexError:
                                            print("It is not your turn! (turn = Player 2")
                                        # global irrig1_use
                                        irrig2_use = "disabled"
                                        irrig_plots.clear()
                                        true = False
                                        break
                                    elif irrig_c == irrig_created[-1]:
                                        irrig_plots.clear()
                                        break

                                elif irrig_plots[1] in every_adjacent_plots.get(irrig_c[1]) and irrig_plots[
                                    1] in every_adjacent_plots.get(
                                        irrig_c[0]):
                                    if irrig_plots[0] == irrig_c[1] or irrig_plots[0] == irrig_c[0]:
                                        irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                        IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                        try:
                                            from main_package.main_file import canvas
                                            canvas.delete(irrigation_created2[-1])
                                            irrigation_created2.remove(irrigation_created2[-1])
                                            if len(irrigation_created2) < 1:
                                                use_irrigation2_btn["state"] = DISABLED
                                        except IndexError:
                                            print("It is not your turn! (turn = Player 2")
                                        irrig2_use = "disabled"
                                        irrig_plots.clear()
                                        true = False
                                        break
                                    elif irrig_c == irrig_created[-1]:
                                        irrig_plots.clear()
                                        break

                                elif irrig_plots[0] == irrig_c[0] and irrig_plots[1] in every_adjacent_plots.get(
                                        irrig_c[1]):
                                    irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                    IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                    try:
                                        from main_package.main_file import canvas
                                        canvas.delete(irrigation_created2[-1])
                                        irrigation_created2.remove(irrigation_created2[-1])
                                        if len(irrigation_created2) < 1:
                                            use_irrigation2_btn["state"] = DISABLED
                                    except IndexError:
                                        print("It is not your turn! (turn = Player 2")
                                    # global irrig1_use
                                    irrig2_use = "disabled"
                                    irrig_plots.clear()
                                    true = False
                                    break

                                elif irrig_plots[1] == irrig_c[1] and irrig_plots[0] in every_adjacent_plots.get(
                                        irrig_c[0]):
                                    irrig_created.append(tuple([irrig_plots[0], irrig_plots[1]]))
                                    IrrigationChannel(irrig_plots[0], irrig_plots[1])

                                    try:
                                        from main_package.main_file import canvas
                                        canvas.delete(irrigation_created2[-1])
                                        irrigation_created2.remove(irrigation_created2[-1])
                                        if len(irrigation_created2) < 1:
                                            use_irrigation2_btn["state"] = DISABLED
                                    except IndexError:
                                        print("It is not your turn! (turn = Player 2")
                                    # global irrig1_use
                                    irrig2_use = "disabled"
                                    irrig_plots.clear()
                                    true = False
                                    break
                                elif irrig_c == irrig_created[-1]:
                                    irrig_plots.clear()
                                    break
                            elif len(irrig_plots) == 1:
                                irrig_plots.clear()
                                break

                else:
                    print("These plots cannot be irrigated!")
                    irrig_plots.clear()
                    break

    if irrig_choice in plots_created:
        irrig2_chosen(irrig_choice)
