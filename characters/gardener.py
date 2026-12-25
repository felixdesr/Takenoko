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

use_gardener = "disabled"
possible_gp = []
actual_plot = "a1"
iterations = 0
rows = [0, 1, 2, 3, 4, 5]
adjacent = []
no_f_adj = []
vertical_plots = []


def gp_plots(plot):
    from plots.create_plot import every_adjacent_plots, plots_created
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

    return possible_gp


def move_gardener(plot_chosen):
    from main_package.main_file import canvas
    from main_package.game_interface import gardener, panda_btn, irrigation_channel_btn, draw_plot_btn
    from plots.create_plot import every_possible_plots, plots_created
    from plots.bamboo import gardener_bamboo
    from weather.actions import turn_rotation

    if plot_chosen == "None":
        global use_gardener
        use_gardener = "active"
        panda_btn["state"] = DISABLED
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
            canvas.coords(gardener, rec_coords[0] + 20, rec_coords[1] - 20, rec_coords[0] + 45, rec_coords[1] + 20)
            canvas.tag_raise(gardener)
            vertical_plots = []
            possible_gp = []
            print(f"Gardener has been moved to {actual_plot}")
            use_gardener = "disabled"
            panda_btn["state"] = ACTIVE
            irrigation_channel_btn["state"] = ACTIVE
            draw_plot_btn["state"] = ACTIVE

            gardener_bamboo(plot_chosen)

            turn_rotation("gardener")

        else:
            print(f"Gardener cannot move to {plot_chosen}!")
            vertical_plots = []
            possible_gp = []
