from plots.create_plot import every_possible_plots
from plots.create_plot import plots_created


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


improvements = ("enclosure", "fertilizer", "watershed")

impvmt_colors = {
    "enclosure": "red",
    "fertilizer": "#964B00",
    "watershed": "blue"
}

impvmt_created = []
pre_selected = 0

watershed_plots = []
enclosure_plots = []
fertilizer_plots = []


# impvmt means improvement
class Improvement:
    def __init__(self, impvmt_choice, plot_selected):
        from plots.bamboo import new_bamboo
        from plots.irrigation import every_irrigated_plots

        pre_selected_nb = 2
        if impvmt_choice == "None":
            pre_selected_nb = 3

        elif impvmt_choice in improvements and plot_selected == "None":
            pre_selected_nb = 1
        elif impvmt_choice in improvements and plot_selected in plots_created:
            pre_selected_nb = 4

        else:
            true = True
            while true:
                impvmt_choice = input("Select your improvement: ")
                if impvmt_choice in improvements:
                    print(f"{impvmt_choice} selected!")
                    true = False
                else:
                    print("This improvement does not exist!")

        if pre_selected_nb == 1:
            plot_selected = plots_created[-1]
            impvmt_coordinates = every_possible_plots.get(plot_selected, "This plot does not exist!")
            if plot_selected in plots_created and plot_selected != "a1" and plot_selected not in impvmt_created:
                from main_package.main_file import canvas
                canvas.create_oval(impvmt_coordinates[0] - POLYGON_HEIGHT / 8,
                                   impvmt_coordinates[1] + POLYGON_HEIGHT / 6,
                                   impvmt_coordinates[0] + POLYGON_HEIGHT / 8,
                                   impvmt_coordinates[1] + POLYGON_HEIGHT / 2.5,
                                   fill=impvmt_colors.get(impvmt_choice))
                impvmt_created.append(plot_selected)

                if impvmt_choice == "watershed":
                    new_bamboo(plot_selected)
                    if plot_selected not in every_irrigated_plots:
                        every_irrigated_plots.append(plot_selected)
                canvas.update()
            elif plot_selected == "a1":
                print("a1 can not have an improvement!")
                print("magenta")
            elif plot_selected not in plots_created and plot_selected in every_possible_plots:
                print(f"{plot_selected} has not been created yet!")
            elif plot_selected in impvmt_created:
                print(f"{plot_selected} already has an improvement!")
            else:
                print("This plot does not exist!")
        elif pre_selected_nb == 2:
            true2 = True
            while true2:
                plot_selected = input("Select your plot: ")
                impvmt_coordinates = every_possible_plots.get(plot_selected, "This plot does not exist!")
                if plot_selected in plots_created and plot_selected != "a1" and plot_selected not in impvmt_created:
                    from main_package.main_file import canvas
                    canvas.create_oval(impvmt_coordinates[0] - POLYGON_HEIGHT / 8,
                                       impvmt_coordinates[1] + POLYGON_HEIGHT / 6,
                                       impvmt_coordinates[0] + POLYGON_HEIGHT / 8,
                                       impvmt_coordinates[1] + POLYGON_HEIGHT / 2.5,
                                       fill=impvmt_colors.get(impvmt_choice))
                    print(f"{impvmt_choice} has been added to {plot_selected}!")
                    impvmt_created.append(plot_selected)
                    canvas.update()
                    true2 = False
                elif plot_selected == "a1":
                    print("a1 can not have an improvement!")
                    print("red")
                elif plot_selected not in plots_created and plot_selected in every_possible_plots:
                    print(f"{plot_selected} has not been created yet!")
                elif plot_selected in impvmt_created:
                    print(f"{plot_selected} already has an improvement!")
                else:
                    print("This plot does not exist!")

        elif pre_selected_nb == 4:
            impvmt_coordinates = every_possible_plots.get(plot_selected, "This plot does not exist!")
            if plot_selected in plots_created and plot_selected != "a1" and plot_selected not in impvmt_created:
                from main_package.main_file import canvas
                canvas.create_oval(impvmt_coordinates[0] - POLYGON_HEIGHT / 8,
                                   impvmt_coordinates[1] + POLYGON_HEIGHT / 6,
                                   impvmt_coordinates[0] + POLYGON_HEIGHT / 8,
                                   impvmt_coordinates[1] + POLYGON_HEIGHT / 2.5,
                                   fill=impvmt_colors.get(impvmt_choice))
                impvmt_created.append(plot_selected)
                print(f"{impvmt_choice} has been added to {plot_selected}!")

                if impvmt_choice == "watershed":
                    watershed_plots.append(plot_selected)
                    new_bamboo(plot_selected)
                    if plot_selected not in every_irrigated_plots:
                        every_irrigated_plots.append(plot_selected)

                elif impvmt_choice == "enclosure":
                    enclosure_plots.append(plot_selected)

                elif impvmt_choice == "fertilizer":
                    fertilizer_plots.append(plot_selected)
                canvas.update()
