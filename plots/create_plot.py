from tkinter import *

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

every_possible_plots = {
    "a1": (INITIAL_X, INITIAL_Y),
    "b1": (INITIAL_X - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "b2": (INITIAL_X + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "b3": (INITIAL_X + POLYGON_WIDTH, INITIAL_Y),
    "b4": (INITIAL_X + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "b5": (INITIAL_X - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "b6": (INITIAL_X - POLYGON_WIDTH, INITIAL_Y),
    "c1": (INITIAL_X - POLYGON_WIDTH, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "c2": (INITIAL_X, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "c3": (INITIAL_X + POLYGON_WIDTH, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "c4": (INITIAL_X + POLYGON_WIDTH + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "c5": (INITIAL_X + POLYGON_WIDTH * 2, INITIAL_Y),
    "c6": (INITIAL_X + POLYGON_WIDTH + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "c7": (INITIAL_X + POLYGON_WIDTH, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "c8": (INITIAL_X, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "c9": (INITIAL_X - POLYGON_WIDTH, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "c10": (INITIAL_X - POLYGON_WIDTH - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "c11": (INITIAL_X - POLYGON_WIDTH * 2, INITIAL_Y),
    "c12": (INITIAL_X - POLYGON_WIDTH - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "d1": (INITIAL_X - POLYGON_WIDTH - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
    "d2": (INITIAL_X - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
    "d3": (INITIAL_X + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
    "d4": (INITIAL_X + POLYGON_WIDTH + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
    "d5": (INITIAL_X + POLYGON_WIDTH * 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "d6": (INITIAL_X + POLYGON_WIDTH * 2 + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "d7": (INITIAL_X + POLYGON_WIDTH * 3, INITIAL_Y),
    "d8": (INITIAL_X + POLYGON_WIDTH * 2 + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "d9": (INITIAL_X + POLYGON_WIDTH * 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "d10": (INITIAL_X + POLYGON_WIDTH + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "d11": (INITIAL_X + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "d12": (INITIAL_X - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "d13": (INITIAL_X - POLYGON_WIDTH - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "d14": (INITIAL_X - POLYGON_WIDTH * 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "d15": (INITIAL_X - POLYGON_WIDTH * 2 - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "d16": (INITIAL_X - POLYGON_WIDTH * 3, INITIAL_Y),
    "d17": (INITIAL_X - POLYGON_WIDTH * 2 - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "d18": (INITIAL_X - POLYGON_WIDTH * 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "e1": (INITIAL_X - POLYGON_WIDTH * 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 4),
    "e2": (INITIAL_X - POLYGON_WIDTH, INITIAL_Y - HEIGHT_BTW_POLYGONS * 4),
    "e3": (INITIAL_X, INITIAL_Y - HEIGHT_BTW_POLYGONS * 4),
    "e4": (INITIAL_X + POLYGON_WIDTH, INITIAL_Y - HEIGHT_BTW_POLYGONS * 4),
    "e5": (INITIAL_X + POLYGON_WIDTH * 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 4),
    "e6": (INITIAL_X + POLYGON_WIDTH * 2 + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
    "e7": (INITIAL_X + POLYGON_WIDTH * 3, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "e8": (INITIAL_X + POLYGON_WIDTH * 3 + POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "e9": (INITIAL_X + POLYGON_WIDTH * 4, INITIAL_Y),
    "e10": (INITIAL_X + POLYGON_WIDTH * 3 + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "e11": (INITIAL_X + POLYGON_WIDTH * 3, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "e12": (INITIAL_X + POLYGON_WIDTH * 2 + POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "e13": (INITIAL_X + POLYGON_WIDTH * 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 4),
    "e14": (INITIAL_X + POLYGON_WIDTH, INITIAL_Y + HEIGHT_BTW_POLYGONS * 4),
    "e15": (INITIAL_X, INITIAL_Y + HEIGHT_BTW_POLYGONS * 4),
    "e16": (INITIAL_X - POLYGON_WIDTH, INITIAL_Y + HEIGHT_BTW_POLYGONS * 4),  # I changed x to be positive
    "e17": (INITIAL_X - POLYGON_WIDTH * 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 4),  # I changed x to be negative
    "e18": (INITIAL_X - POLYGON_WIDTH * 2 - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS * 3),
    "e19": (INITIAL_X - POLYGON_WIDTH * 3, INITIAL_Y + HEIGHT_BTW_POLYGONS * 2),
    "e20": (INITIAL_X - POLYGON_WIDTH * 3 - POLYGON_WIDTH / 2, INITIAL_Y + HEIGHT_BTW_POLYGONS),
    "e21": (INITIAL_X - POLYGON_WIDTH * 4, INITIAL_Y),
    "e22": (INITIAL_X - POLYGON_WIDTH * 3 - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS),
    "e23": (INITIAL_X - POLYGON_WIDTH * 3, INITIAL_Y - HEIGHT_BTW_POLYGONS * 2),
    "e24": (INITIAL_X - POLYGON_WIDTH * 2 - POLYGON_WIDTH / 2, INITIAL_Y - HEIGHT_BTW_POLYGONS * 3),
}

every_adjacent_plots = {
    "a1": ("b1", "b2", "b3", "b4", "b5", "b6"),
    "b1": ("c1", "c2", "b2", "a1", "b6", "c12"),
    "b2": ("c2", "c3", "c4", "b3", "a1", "b1"),
    "b3": ("b2", "c4", "c5", "c6", "b4", "a1"),
    "b4": ("a1", "b3", "c6", "c7", "c8", "b5"),
    "b5": ("b6", "a1", "b4", "c8", "c9", "c10"),
    "b6": ("c12", "b1", "a1", "b5", "c10", "c11"),
    "c1": ("d1", "d2", "c2", "b1", "c12", "d18"),
    "c2": ("d2", "d3", "c3", "b2", "b1", "c1"),
    "c3": ("d3", "d4", "d5", "c4", "b2", "c2"),
    "c4": ("c3", "d5", "d6", "c5", "b3", "b2"),
    "c5": ("c4", "d6", "d7", "d8", "c6", "b3"),
    "c6": ("b3", "c5", "d8", "d9", "c7", "b4"),
    "c7": ("b4", "c6", "d9", "d10", "d11", "c8"),
    "c8": ("b5", "b4", "c7", "d11", "d12", "c9"),
    "c9": ("c10", "b5", "c8", "d12", "d13", "d14"),
    "c10": ("c11", "b6", "b5", "c9", "d14", "d15"),
    "c11": ("d17", "c12", "b6", "c10", "d15", "d16"),
    "c12": ("d18", "c1", "b1", "b6", "c11", "d17"),
    "d1": ("e1", "e2", "d2", "c1", "d18", "e24"),
    "d2": ("e2", "e3", "d3", "c2", "c1", "d1"),
    "d3": ("e3", "e4", "d4", "c3", "c2", "d2"),
    "d4": ("e4", "e5", "e6", "d5", "c3", "d3"),
    "d5": ("d4", "e6", "e7", "d6", "c4", "c3"),
    "d6": ("d5", "e7", "e8", "d7", "c5", "c4"),
    "d7": ("d6", "e8", "e9", "e10", "d8", "c5"),
    "d8": ("c5", "d7", "e10", "e11", "d9", "c6"),
    "d9": ("c6", "d8", "e11", "e12", "d10", "c7"),
    "d10": ("c7", "d9", "e12", "e13", "e14", "d11"),
    "d11": ("c8", "c7", "d10", "e14", "e15", "d12"),
    "d12": ("c9", "c8", "d11", "e15", "d13", "e16"),
    "d13": ("d14", "c9", "d12", "e16", "e17", "e18"),
    "d14": ("d15", "c10", "c9", "d13", "e18", "e19"),
    "d15": ("d16", "c11", "c10", "d14", "e19", "e20"),
    "d16": ("e22", "d17", "c11", "d15", "e20", "e21"),
    "d17": ("e23", "d18", "c12", "c11", "d16", "e22"),
    "d18": ("e24", "d1", "c1", "c12", "d17", "e23"),
    "e1": ("f", "f", "e2", "d1", "e24", "f"),
    "e2": ("f", "f", "e3", "d2", "d1", "e1"),
    "e3": ("f", "f", "e4", "d3", "d2", "e2"),
    "e4": ("f", "f", "e5", "d4", "d3", "e3"),
    "e5": ("f", "f", "f", "e6", "d4", "e4"),
    "e6": ("e5", "f", "f",  "e7", "d5", "d4"),
    "e7": ("e6", "f", "f",  "e8", "d6", "d5"),
    "e8": ("e7", "f", "f",  "e9", "d7", "d6"),
    "e9": ("e8", "f", "f", "f", "e10", "d7"),
    "e10": ("d7", "e9", "f", "f", "e11", "d8"),
    "e11": ("d8", "e10", "f", "f", "e12", "d9"),
    "e12": ("d9", "e11", "f", "f", "e13", "d10"),
    "e13": ("d10", "e12", "f", "f", "f", "e14"),
    "e14": ("d11", "d10", "e13", "f", "f", "e15"),
    "e15": ("d12", "d11", "e14", "f", "f", "e16"),
    "e16": ("d13", "d12", "e15", "f", "f", "e17"),
    "e17": ("e18", "d13", "e16", "f", "f", "f"),
    "e18": ("e19", "d14", "d13", "e17", "f", "f"),
    "e19": ("e20", "d15", "d14", "e18", "f", "f"),
    "e20": ("e21", "d16", "d15", "e19", "f", "f"),
    "e21": ("f", "e22", "d16", "e20", "f", "f"),
    "e22": ("f", "e23", "d17", "d16", "e21", "f"),
    "e23": ("f", "e24", "d18", "d17", "e22", "f"),
    "e24": ("f", "e1", "d1", "d18", "e23", "f"),
}

plots_created = []

buttons_created = []
button_names = []

button_colors = {
    "blue": ["#006cce", "blue"],
    "pink": ["#ed62f1", "pink"],
    "yellow": ["#fcc51f", "yellow"],
    "green": ["#1fd322", "green"]
}
plot_color = ""
chosen_list_colors = []

impvmt_arg = ""
chosen_list_impvmt = []

adjacent_plot_btn1 = Button()
adjacent_plot_btn2 = Button()
adjacent_plot_btn3 = Button()
adjacent_plot_btn4 = Button()
adjacent_plot_btn5 = Button()
adjacent_plot_btn6 = Button()

text_c_butn = ""

dic_plot_color = {}


class Plot:
    def __init__(self, plot_color, plot_choice, impvmt_arg):

        def pre_c_btn():
            from characters.gardener import use_gardener, move_gardener
            from characters.panda import use_panda, move_panda
            # print(pre_chosen_btn["text"])
            text_pre_c_btn = pre_chosen_btn["text"]

            if use_gardener == "active":
                move_gardener(text_pre_c_btn)
            elif use_panda == "active":
                move_panda(text_pre_c_btn)

            return text_pre_c_btn

        def plot_btn():
            print(plot_btn["text"])
            text_plot_btn = plot_btn["text"]
            return text_plot_btn

        value = 0
        true = True
        while true:
            from main_package.main_file import canvas, window
            plot_coordinates = every_possible_plots.get(plot_choice)
            if (plot_choice in every_possible_plots and plot_choice not in plots_created
                    and value == 0 and plot_color != "adj_btns"):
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

                pre_chosen_btn = Button(window,
                                        text=plot_choice,
                                        background=button_colors.get(plot_color)[0],
                                        activebackground=button_colors.get(plot_color)[1],
                                        activeforeground="black",
                                        height=1, width=3,
                                        command=pre_c_btn)
                pre_chosen_btn.place(x=every_possible_plots.get(plot_choice)[0] - 15,
                                     y=every_possible_plots.get(plot_choice)[1] - 15)
                plots_created.append(plot_choice)
                buttons_created.append(plot_choice)
                canvas.update()
                chosen_list_colors.append(plot_color)
                Plot("adj_btns", plot_choice, "None")
                # true = False
                break

            else:
                if plot_choice != "None" and plot_color != "adj_btns":
                    plot_choice = input("Select your plot: ")
                    plot_coordinates = every_possible_plots.get(plot_choice, "This plot does not exist!")
                    adjacent_plots = every_adjacent_plots.get(plot_choice, "This plot does not exist!")
                    for plot in adjacent_plots:
                        if plot_choice in plots_created:
                            print(f"{plot_choice} is already created!")
                            break
                        elif plot in plots_created:
                            if plot_choice in plots_created:
                                print(f"{plot_choice} is already created!")
                            elif plot_choice in every_possible_plots and plot_choice not in plots_created:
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

                                plot_btn = Button(window,
                                                  text=plot_choice,
                                                  background=button_colors.get(plot_color)[0],
                                                  activebackground=button_colors.get(plot_color)[1],
                                                  activeforeground="black",
                                                  height=1, width=3,
                                                  command=plot_btn)
                                plot_btn.place(x=every_possible_plots.get(plot_choice)[0] - 15,
                                               y=every_possible_plots.get(plot_choice)[1] - 15)
                                plots_created.append(plot_choice)
                                buttons_created.append(plot_choice)
                                canvas.update()
                                chosen_list_colors.append(plot_color)
                                true = False
                                break

                        elif plot not in plots_created and plot in every_possible_plots and adjacent_plots[-1] == plot:
                            print(f"There is no adjacent plot to {plot_choice}")
                            value = 1
                            break

                        elif plot_choice not in every_possible_plots:
                            print("This plot does not exist!")
                            value = 1
                            break
                elif plot_choice == "None":
                    # true = False
                    break
                elif plot_color == "adj_btns":
                    # true = False
                    break

        if plot_color == "pink" or plot_color == "yellow" or plot_color == "green":
            chosen_list_colors.append(plot_color)
        if impvmt_arg == "enclosure" or impvmt_arg == "fertilizer" or impvmt_arg == "watershed" or impvmt_arg == "None":
            chosen_list_impvmt.append(impvmt_arg)
        adjacent_plots = every_adjacent_plots.get(plot_choice, "This plot does not exist!")

        from main_package.main_file import canvas, window

        def c_butn(choice_plot):
            # from weather.actions import turn
            from plots.get_use_irrigation import use_irrigation1, irrig1_use, irrig2_use, use_irrigation2
            from plots.get_use_improvement import use_improvement1, use_improvement2, impvmt_use1, impvmt_use2
            from plots.improvements import impvmt_created
            from characters.gardener import use_gardener, move_gardener
            from characters.panda import use_panda, move_panda
            from objective_cards.get_use_obj import obj1_use, obj2_use, complete_obj
            from main_package.game_interface import actual_turn
            from weather.weather_dice import roll_dice, rain_use
            # print(choice_plot)
            global text_c_butn
            text_c_butn = choice_plot

            turn = int(actual_turn["text"])

            if turn == 1:
                if irrig1_use == "active":
                    use_irrigation1(text_c_butn)
                elif impvmt_use1 == "active" and text_c_butn not in impvmt_created:
                    use_improvement1("None", text_c_butn, "None")
                elif use_gardener == "active":
                    move_gardener(text_c_butn)
                elif use_panda == "active":
                    move_panda(text_c_butn)
                elif obj1_use == "active":
                    complete_obj("None", text_c_butn)
                elif rain_use == "active":
                    roll_dice(text_c_butn)
            elif turn == 2:
                if irrig2_use == "active":
                    use_irrigation2(text_c_butn)
                elif impvmt_use2 == "active" and text_c_butn not in impvmt_created:
                    use_improvement2("None", text_c_butn, "None")
                elif use_gardener == "active":
                    move_gardener(text_c_butn)
                elif use_panda == "active":
                    move_panda(text_c_butn)
                elif obj2_use == "active":
                    complete_obj("None", text_c_butn)
                elif rain_use == "active":
                    roll_dice(text_c_butn)

        def adj_plot_butn(plot_choice2, plot_color2, impvmt_arg2):
            from main_package.game_interface import draw_plot_btn
            from plots.improvements import Improvement
            from plots.bamboo import new_bamboo
            from plots.irrigation import every_irrigated_plots
            from plots.improvements import enclosure_plots, fertilizer_plots, watershed_plots
            from weather.actions import turn_rotation
            draw_plot_btn["state"] = ACTIVE
            global plot_color
            plot_color = plot_color2
            plot_color = chosen_list_colors[-1]
            global impvmt_arg
            impvmt_arg = impvmt_arg2
            impvmt_arg = chosen_list_impvmt[-1]
            if plot_choice2 in every_possible_plots:
                plot_coordinates_rn = every_possible_plots.get(plot_choice2, "This plot does not exist!")
                canvas.create_polygon(plot_coordinates_rn[0] - POLYGON_WIDTH / 2,
                                      plot_coordinates_rn[1] + POLYGON_WIDTH / 4,
                                      plot_coordinates_rn[0], plot_coordinates_rn[1] + POLYGON_HEIGHT / 2,
                                      plot_coordinates_rn[0] + POLYGON_WIDTH / 2,
                                      plot_coordinates_rn[1] + POLYGON_WIDTH / 4,
                                      plot_coordinates_rn[0] + POLYGON_WIDTH / 2,
                                      plot_coordinates_rn[1] - POLYGON_WIDTH / 4,
                                      plot_coordinates_rn[0], plot_coordinates_rn[1] - POLYGON_HEIGHT / 2,
                                      plot_coordinates_rn[0] - POLYGON_WIDTH / 2,
                                      plot_coordinates_rn[1] - POLYGON_WIDTH / 4,
                                      fill=plot_color)

                dic_plot_color[plot_choice2] = plot_color

                if impvmt_arg == "enclosure":
                    enclosure_plots.append(plot_choice2)
                elif impvmt_arg == "fertilizer":
                    fertilizer_plots.append(plot_choice2)
                elif impvmt_arg == "watershed":
                    watershed_plots.append(plot_choice2)

                if plot_choice2 in every_adjacent_plots.get("a1") and impvmt_arg != "watershed":
                    new_bamboo(plot_choice2)
                    every_irrigated_plots.append(plot_choice2)

                turn_rotation("plots")

                chosen_plot_btn = Button(window,
                                         text=plot_choice2,
                                         background=button_colors.get(plot_color)[0],
                                         activebackground=button_colors.get(plot_color)[1],
                                         activeforeground="black",
                                         height=1, width=3,
                                         command=lambda: c_butn(plot_choice2))
                chosen_plot_btn.place(x=every_possible_plots.get(plot_choice2)[0] - 15,
                                      y=every_possible_plots.get(plot_choice2)[1] - 15)
                plots_created.append(plot_choice2)
                buttons_created.append(plot_choice2)
                Improvement(impvmt_arg, "None")

                canvas.update()

                Plot("adj_btns", plot_choice2, "None")

        if (adjacent_plots[0] not in buttons_created and plot_choice != "None" and
                plot_color != "blue" and len(adjacent_plots) >= 1) and adjacent_plots[0] != "f":
            global adjacent_plot_btn1
            adjacent_plot_btn1 = Button(window,
                                        text=adjacent_plots[0],
                                        background="beige",
                                        activebackground="beige",
                                        activeforeground="black",
                                        height=1, width=3,
                                        command=lambda: adj_plot_butn(adjacent_plots[0], plot_color, impvmt_arg))
            adjacent_plot_btn1.place(x=every_possible_plots.get(adjacent_plots[0])[0] - 15,
                                     y=every_possible_plots.get(adjacent_plots[0])[1] - 15)
            buttons_created.append(adjacent_plots[0])
            button_names.append(adjacent_plot_btn1)

        if (adjacent_plots[1] not in buttons_created and plot_choice != "None" and
                plot_color != "blue" and len(adjacent_plots) >= 2) and adjacent_plots[1] != "f":
            global adjacent_plot_btn2
            adjacent_plot_btn2 = Button(window,
                                        text=adjacent_plots[1],
                                        background="beige",
                                        activebackground="beige",
                                        activeforeground="black",
                                        height=1, width=3,
                                        command=lambda: adj_plot_butn(adjacent_plots[1], plot_color, impvmt_arg))
            adjacent_plot_btn2.place(x=every_possible_plots.get(adjacent_plots[1])[0] - 15,
                                     y=every_possible_plots.get(adjacent_plots[1])[1] - 15)
            buttons_created.append(adjacent_plots[1])
            button_names.append(adjacent_plot_btn2)

        if (adjacent_plots[2] not in buttons_created and plot_choice != "None" and
                plot_color != "blue" and len(adjacent_plots) >= 3) and adjacent_plots[2] != "f":
            global adjacent_plot_btn3
            adjacent_plot_btn3 = Button(window,
                                        text=adjacent_plots[2],
                                        background="beige",
                                        activebackground="beige",
                                        activeforeground="black",
                                        height=1, width=3,
                                        command=lambda: adj_plot_butn(adjacent_plots[2], plot_color, impvmt_arg))
            adjacent_plot_btn3.place(x=every_possible_plots.get(adjacent_plots[2])[0] - 15,
                                     y=every_possible_plots.get(adjacent_plots[2])[1] - 15)
            buttons_created.append(adjacent_plots[2])
            button_names.append(adjacent_plot_btn3)
            if adjacent_plots[2] == adjacent_plots[-1]:

                for button in button_names:
                    button["state"] = DISABLED
        elif adjacent_plots[2] in buttons_created and adjacent_plots[2] == adjacent_plots[-1]:
            if adjacent_plots[2] == adjacent_plots[-1]:
                for button in button_names:
                    button["state"] = DISABLED

        try:
            if (adjacent_plots[3] not in buttons_created and plot_choice != "None" and
                    plot_color != "blue" and len(adjacent_plots) >= 4) and adjacent_plots[3] != "f":
                global adjacent_plot_btn4
                adjacent_plot_btn4 = Button(window,
                                            text=adjacent_plots[3],
                                            background="beige",
                                            activebackground="beige",
                                            activeforeground="black",
                                            height=1, width=3,
                                            command=lambda: adj_plot_butn(adjacent_plots[3], plot_color, impvmt_arg))
                adjacent_plot_btn4.place(x=every_possible_plots.get(adjacent_plots[3])[0] - 15,
                                         y=every_possible_plots.get(adjacent_plots[3])[1] - 15)
                buttons_created.append(adjacent_plots[3])
                button_names.append(adjacent_plot_btn4)
                if adjacent_plots[3] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED

            elif adjacent_plots[3] in buttons_created and adjacent_plots[3] == adjacent_plots[-1]:
                if adjacent_plots[3] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED

            if (adjacent_plots[4] not in buttons_created and plot_choice != "None" and
                    plot_color != "blue" and len(adjacent_plots) >= 5) and adjacent_plots[4] != "f":
                global adjacent_plot_btn5
                adjacent_plot_btn5 = Button(window,
                                            text=adjacent_plots[4],
                                            background="beige",
                                            activebackground="beige",
                                            activeforeground="black",
                                            height=1, width=3,
                                            command=lambda: adj_plot_butn(adjacent_plots[4], plot_color, impvmt_arg))
                adjacent_plot_btn5.place(x=every_possible_plots.get(adjacent_plots[4])[0] - 15,
                                         y=every_possible_plots.get(adjacent_plots[4])[1] - 15)
                buttons_created.append(adjacent_plots[4])
                button_names.append(adjacent_plot_btn5)
                if adjacent_plots[4] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED
            elif adjacent_plots[4] in buttons_created and adjacent_plots[4] == adjacent_plots[-1]:
                if adjacent_plots[4] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED

            if (adjacent_plots[5] not in buttons_created and plot_choice != "None" and
                    plot_color != "blue" and len(adjacent_plots) >= 6) and adjacent_plots[5] != "f":
                global adjacent_plot_btn6
                adjacent_plot_btn6 = Button(window,
                                            text=adjacent_plots[5],
                                            background="beige",
                                            activebackground="beige",
                                            activeforeground="black",
                                            height=1, width=3,
                                            command=lambda: adj_plot_butn(adjacent_plots[5], plot_color, impvmt_arg))
                adjacent_plot_btn6.place(x=every_possible_plots.get(adjacent_plots[5])[0] - 15,
                                         y=every_possible_plots.get(adjacent_plots[5])[1] - 15)
                buttons_created.append(adjacent_plots[5])
                button_names.append(adjacent_plot_btn6)
                if adjacent_plots[5] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED
            elif adjacent_plots[5] in buttons_created and adjacent_plots[5] == adjacent_plots[-1]:
                if adjacent_plots[5] == adjacent_plots[-1]:
                    for button in button_names:
                        button["state"] = DISABLED

            canvas.update()
        except IndexError:
            pass

        if plot_color == "adj_btns":
            print(f"{plot_choice} has been created!")
