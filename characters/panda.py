from tkinter import *
# from characters.gardener import gp_plots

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

use_panda = "disabled"
possible_gp = []
actual_plot = "a1"
iterations = 0
rows = [0, 1, 2, 3, 4, 5]
adjacent = []
no_f_adj = []
vertical_plots = []


def gp_plots(plot):
    from plots.create_plot import every_adjacent_plots, plots_created
    from plots.improvements import enclosure_plots
    global possible_gp
    global iterations
    if plot == actual_plot:
        for adj_plot in every_adjacent_plots.get(plot):
            if adj_plot != "f" and adj_plot in plots_created:
                possible_gp.append(adj_plot)

    for row in rows:
        if every_adjacent_plots.get(actual_plot)[row] != "f":
            plot = every_adjacent_plots.get(actual_plot)[row]
        true = True
        while true:
            if every_adjacent_plots[plot][row] == "f":
                iterations = 0
                true = False

            elif plot not in plots_created:
                iterations = 0
                true = False

            else:
                if every_adjacent_plots.get(plot)[row] in plots_created:
                    iterations += 1
                    possible_gp.append(every_adjacent_plots.get(plot)[row])
                    plot = every_adjacent_plots.get(plot)[row]
                    if iterations == 7:
                        iterations = 0
                        true = False
                else:
                    true = False

    for enclosure in enclosure_plots:
        if enclosure in possible_gp:
            possible_gp.remove(enclosure)

    return possible_gp


def move_panda(plot_chosen):
    from main_package.main_file import canvas
    from main_package.game_interface import panda, gardener_btn, irrigation_channel_btn, draw_plot_btn
    from plots.create_plot import every_possible_plots, plots_created
    from plots.bamboo import eat_bamboo
    from weather.actions import turn_rotation
    if plot_chosen == "None":
        global use_panda
        use_panda = "active"
        gardener_btn["state"] = DISABLED
        irrigation_channel_btn["state"] = DISABLED
        draw_plot_btn["state"] = DISABLED

    elif plot_chosen in plots_created:
        global actual_plot
        global vertical_plots
        global possible_gp
        vertical_plots = gp_plots(actual_plot)
        if plot_chosen in vertical_plots:
            actual_plot = plot_chosen
            rec_coords = every_possible_plots.get(actual_plot)
            canvas.coords(panda, rec_coords[0] - 45, rec_coords[1] - 20, rec_coords[0] - 20, rec_coords[1] + 20)
            canvas.tag_raise(panda)
            vertical_plots = []
            possible_gp = []
            print(f"Panda has been moved to {actual_plot}")
            use_panda = "disabled"
            gardener_btn["state"] = ACTIVE
            irrigation_channel_btn["state"] = ACTIVE
            draw_plot_btn["state"] = ACTIVE

            eat_bamboo(actual_plot)

            turn_rotation("panda")

        else:
            print(f"Panda cannot move to {plot_chosen}!")
            vertical_plots = []
            possible_gp = []
