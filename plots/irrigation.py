from tkinter import *
from plots.create_plot import every_possible_plots
from math import sqrt

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPACE_SIZE = 100
RAPPORT_POLYGON = 0.868686868686868686868686
POLYGON_WIDTH = SPACE_SIZE
POLYGON_HEIGHT = SPACE_SIZE / RAPPORT_POLYGON
VERTICAL_EDGE = 55
HORIZONTAL_EDGE = 2
INITIAL_X = GAME_WIDTH / 2
INITIAL_Y = GAME_HEIGHT / 2
RAPPORT_HEIGHT_BTW_POLYGONS = 0.8466666666666666666
HEIGHT_BTW_POLYGONS = SPACE_SIZE * RAPPORT_HEIGHT_BTW_POLYGONS

every_irrigated_plots = []


def irrig_distance(irrig_plot1, irrig_plot2):
    distance = sqrt((every_possible_plots.get(irrig_plot1)[0] - every_possible_plots.get(irrig_plot2)[0]) ** 2 +
                    (every_possible_plots.get(irrig_plot1)[1] - every_possible_plots.get(irrig_plot2)[1]) ** 2)
    return distance


def middle_coords(irrig_plot1, irrig_plot2):
    middle_coordinates = ((every_possible_plots.get(irrig_plot1)[0] + every_possible_plots.get(irrig_plot2)[0]) / 2,
                          (every_possible_plots.get(irrig_plot1)[1] + every_possible_plots.get(irrig_plot2)[1]) / 2)
    return middle_coordinates


class IrrigationChannel:
    def __init__(self, irrig_choice1, irrig_choice2):
        from plots.get_use_irrigation import irrig_help
        from main_package.main_file import canvas
        from main_package.game_interface import draw_plot_btn, irrigation_channel_btn
        from plots.bamboo import new_bamboo

        distance_r = irrig_distance(irrig_choice1, irrig_choice2)
        middle_r = middle_coords(irrig_choice1, irrig_choice2)
        if distance_r == 100:
            canvas.create_line(middle_r[0], middle_r[1] - VERTICAL_EDGE / 2,
                               middle_r[0], middle_r[1] + VERTICAL_EDGE / 2,
                               fill="blue", width=5)
        elif distance_r <= 99:
            if every_possible_plots.get(irrig_choice1)[0] > every_possible_plots.get(irrig_choice2)[0]:
                if every_possible_plots.get(irrig_choice1)[1] > every_possible_plots.get(irrig_choice2)[1]:
                    canvas.create_line(middle_r[0] - POLYGON_WIDTH / 4, middle_r[1] + 16,
                                       middle_r[0] + POLYGON_WIDTH / 4, middle_r[1] - 16,
                                       fill="blue", width=5)
                if every_possible_plots.get(irrig_choice1)[1] < every_possible_plots.get(irrig_choice2)[1]:
                    canvas.create_line(middle_r[0] - POLYGON_WIDTH / 4, middle_r[1] - 16,
                                       middle_r[0] + POLYGON_WIDTH / 4, middle_r[1] + 16,
                                       fill="blue", width=5)
            elif every_possible_plots.get(irrig_choice1)[0] < every_possible_plots.get(irrig_choice2)[0]:
                if every_possible_plots.get(irrig_choice1)[1] > every_possible_plots.get(irrig_choice2)[1]:
                    canvas.create_line(middle_r[0] - POLYGON_WIDTH / 4, middle_r[1] - 16,
                                       middle_r[0] + POLYGON_WIDTH / 4, middle_r[1] + 16,
                                       fill="blue", width=5)
                if every_possible_plots.get(irrig_choice1)[1] < every_possible_plots.get(irrig_choice2)[1]:
                    canvas.create_line(middle_r[0] - POLYGON_WIDTH / 4, middle_r[1] + 16,
                                       middle_r[0] + POLYGON_WIDTH / 4, middle_r[1] - 16,
                                       fill="blue", width=5)

        irrig_help.destroy()
        draw_plot_btn["state"] = ACTIVE
        irrigation_channel_btn["state"] = ACTIVE

        if irrig_choice1 not in every_irrigated_plots:
            new_bamboo(irrig_choice1)
            every_irrigated_plots.append(irrig_choice1)
        if irrig_choice2 not in every_irrigated_plots:
            new_bamboo(irrig_choice2)
            every_irrigated_plots.append(irrig_choice2)

        print(f"An irrigation channel between {irrig_choice1} and {irrig_choice2} has been created!")
