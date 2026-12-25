from tkinter import *
# from weather.actions import turn

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPEED = 50
SPACE_SIZE = 100
POLYGON_WIDTH = SPACE_SIZE
INITIAL_X = GAME_WIDTH / 2
INITIAL_Y = GAME_HEIGHT / 2

dic_plot_bamboo = {}


def new_bamboo(irrigated):
    from main_package.main_file import window
    from plots.create_plot import every_possible_plots, dic_plot_color
    from plots.improvements import fertilizer_plots
    if irrigated not in fertilizer_plots:
        bamboo_count = Label(window, text="1", font=("Helvetica", 15), background=dic_plot_color.get(irrigated))
        bamboo_count.place(x=every_possible_plots.get(irrigated)[0] - 8, y=every_possible_plots.get(irrigated)[1] - 45)
        dic_plot_bamboo[irrigated] = bamboo_count
    elif irrigated in fertilizer_plots:
        bamboo_count = Label(window, text="2", font=("Helvetica", 15), background=dic_plot_color.get(irrigated))
        bamboo_count.place(x=every_possible_plots.get(irrigated)[0] - 8, y=every_possible_plots.get(irrigated)[1] - 45)
        dic_plot_bamboo[irrigated] = bamboo_count


def gardener_bamboo(plot_added_bamboo):
    from plots.create_plot import dic_plot_color, every_adjacent_plots, plots_created
    from plots.irrigation import every_irrigated_plots
    from plots.improvements import fertilizer_plots
    if plot_added_bamboo in every_irrigated_plots:
        # plot_color = dic_plot_color.get(plot_added_bamboo)
        bamboo_nb = dic_plot_bamboo.get(plot_added_bamboo)
        bamboo_nb = int(bamboo_nb["text"])
        if plot_added_bamboo not in fertilizer_plots and bamboo_nb < 4:
            bamboo_new_nb = str(bamboo_nb + 1)
            dic_plot_bamboo.get(plot_added_bamboo)["text"] = bamboo_new_nb
        elif plot_added_bamboo in fertilizer_plots and bamboo_nb < 3:
            bamboo_new_nb = str(bamboo_nb + 2)
            dic_plot_bamboo.get(plot_added_bamboo)["text"] = bamboo_new_nb
        elif plot_added_bamboo in fertilizer_plots and bamboo_nb == 3:
            bamboo_new_nb = str(bamboo_nb + 1)
            dic_plot_bamboo.get(plot_added_bamboo)["text"] = bamboo_new_nb

        for plot in every_adjacent_plots.get(plot_added_bamboo):
            if (plot != "a1" and plot in plots_created and plot in every_irrigated_plots and
                    dic_plot_color.get(plot_added_bamboo) == dic_plot_color.get(plot)):
                bamboo_nb = dic_plot_bamboo.get(plot)
                bamboo_nb = int(bamboo_nb["text"])
                if plot not in fertilizer_plots and bamboo_nb < 4:
                    bamboo_new_nb = str(bamboo_nb + 1)
                    dic_plot_bamboo.get(plot)["text"] = bamboo_new_nb
                elif plot in fertilizer_plots and bamboo_nb < 3:
                    bamboo_new_nb = str(bamboo_nb + 2)
                    dic_plot_bamboo.get(plot)["text"] = bamboo_new_nb


def eat_bamboo(eaten_plot):
    from main_package.game_interface import (pink_bamboo1, yellow_bamboo1, green_bamboo1,
                                             pink_bamboo2, yellow_bamboo2, green_bamboo2)
    from plots.create_plot import dic_plot_color

    from main_package.game_interface import actual_turn

    turn = int(actual_turn["text"])

    bamboo_count = None

    try:
        bamboo_count = dic_plot_bamboo.get(eaten_plot)["text"]
    except TypeError:
        pass

    if bamboo_count is None:
        print("None")
        pass

    elif int(bamboo_count) == 0:
        print("No bamboo to be eaten here!")
        pass

    else:
        dic_plot_bamboo.get(eaten_plot)["text"] = str(int(bamboo_count) - 1)
        plot_color = dic_plot_color.get(eaten_plot)
        if turn == 1:
            if plot_color == "pink":
                pink_bamboo1["text"] = int(pink_bamboo1["text"]) + 1
            elif plot_color == "yellow":
                yellow_bamboo1["text"] = int(yellow_bamboo1["text"]) + 1
            elif plot_color == "green":
                green_bamboo1["text"] = int(green_bamboo1["text"]) + 1
        if turn == 2:
            if plot_color == "pink":
                pink_bamboo2["text"] = int(pink_bamboo2["text"]) + 1
            elif plot_color == "yellow":
                yellow_bamboo2["text"] = int(yellow_bamboo2["text"]) + 1
            elif plot_color == "green":
                green_bamboo2["text"] = int(green_bamboo2["text"]) + 1
