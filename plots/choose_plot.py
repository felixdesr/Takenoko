import random
from tkinter import *

every_possible_plot_types = {
    "pink_color": ("pink", "pink", "pink", "pink", "pink_enclosure", "pink_fertilizer", "pink_watershed"),
    "yellow_color": ("yellow", "yellow", "yellow", "yellow", "yellow", "yellow", "yellow_enclosure",
                     "yellow_fertilizer", "yellow_watershed"),
    "green_color": ("green", "green", "green", "green", "green", "green", "green", "green", "green_enclosure",
                    "green_fertilizer", "green_watershed")

}

plot_types = ["pink", "pink", "pink", "pink", "pink_enclosure",
              "pink_fertilizer", "pink_watershed",
              "yellow", "yellow", "yellow", "yellow", "yellow", "yellow",
              "yellow_enclosure", "yellow_fertilizer", "yellow_watershed",
              "green", "green", "green", "green", "green", "green", "green", "green",
              "green_enclosure", "green_fertilizer", "green_watershed"]

# plot_option_test_list = []

plot_option1 = Button()
plot_option2 = Button()
plot_option3 = Button()

test = "hm"


def choose_plot():
    from main_package.main_file import canvas, window
    from plots.create_plot import Plot
    from main_package.game_interface import draw_plot_btn
    draw_plot_btn["state"] = DISABLED
    # print(f"{random.choices(plot_types, k=3)} are your options.")
    plot_options = random.choices(plot_types, k=3)

    # print(f"{plot_options} are your options.")

    def plot_option_chosen(plot_option):
        from plots.create_plot import button_names, every_adjacent_plots, plots_created
        for button in button_names:
            temp_adjacent = every_adjacent_plots.get(button["text"])
            list_temp_adj = list(temp_adjacent)
            if "a1" in temp_adjacent:
                button["state"] = ACTIVE
            else:
                for plot in plots_created:
                    if plot in list_temp_adj:
                        list_temp_adj.remove(plot)
                        if len(list_temp_adj) < 5:
                            button["state"] = ACTIVE

        plot_option1_rn.destroy()
        plot_option2_rn.destroy()
        plot_option3_rn.destroy()

        true = True
        while true:

            # plot_option = input("Select your option: ")
            if (plot_option == "pink" or plot_option == "pink_enclosure"
                    or plot_option == "pink_fertilizer" or plot_option == "pink_watershed"
                    and plot_option in plot_options):
                if plot_option == "pink":
                    Plot("pink", "None", "None")
                elif plot_option == "pink_enclosure":
                    Plot("pink", "None", "enclosure")
                    # impvmt_enclosure = Improvement("enclosure")
                elif plot_option == "pink_fertilizer":
                    Plot("pink", "None", "fertilizer")
                    # impvmt_fertilizer = Improvement("fertilizer")
                elif plot_option == "pink_watershed":
                    Plot("pink", "None", "watershed")
                    # impvmt_watershed = Improvement("watershed")
                true = False
                plot_types.remove(plot_option)
            elif (plot_option == "yellow" or plot_option == "yellow_enclosure"
                  or plot_option == "yellow_fertilizer" or plot_option == "yellow_watershed"
                  and plot_option in plot_options):
                if plot_option == "yellow":
                    Plot("yellow", "None", "None")
                elif plot_option == "yellow_enclosure":
                    Plot("yellow", "None", "enclosure")
                    # impvmt_enclosure = Improvement("enclosure")
                elif plot_option == "yellow_fertilizer":
                    Plot("yellow", "None", "fertilizer")
                    # impvmt_fertilizer = Improvement("fertilizer")
                elif plot_option == "yellow_watershed":
                    Plot("yellow", "None", "watershed")
                    # impvmt_watershed = Improvement("watershed")
                plot_types.remove(plot_option)
                true = False
            elif (plot_option == "green" or plot_option == "green_enclosure"
                  or plot_option == "green_fertilizer" or plot_option == "green_watershed"
                  and plot_option in plot_options):
                if plot_option == "green":
                    Plot("green", "None", "None")
                elif plot_option == "green_enclosure":
                    Plot("green", "None", "enclosure")
                    # impvmt_enclosure = Improvement("enclosure")
                elif plot_option == "green_fertilizer":
                    Plot("green", "None", "fertilizer")
                    # impvmt_fertilizer = Improvement("fertilizer")
                elif plot_option == "green_watershed":
                    Plot("green", "None", "watershed")
                    # impvmt_watershed = Improvement("watershed")
                plot_types.remove(plot_option)
                true = False
            elif plot_option not in plot_options:
                print("This is not in your options!")
            else:
                print("Something's wrong")
            canvas.update()

    option_coordinates = [400, 100]
    plot_option1_rn = Button(window,
                             text=plot_options[0],
                             background="#bcbcbc",
                             activebackground="#999999",
                             activeforeground="black",
                             height=1, width=15,
                             command=lambda: plot_option_chosen(plot_options[0]))
    plot_option1_rn.place(x=option_coordinates[0] + 65, y=option_coordinates[1] - 65)

    plot_option2_rn = Button(window,
                             text=plot_options[1],
                             background="#bcbcbc",
                             activebackground="#999999",
                             activeforeground="black",
                             height=1, width=15,
                             command=lambda: plot_option_chosen(plot_options[1]))
    plot_option2_rn.place(x=option_coordinates[0] + 65, y=option_coordinates[1] - 32)

    plot_option3_rn = Button(window,
                             text=plot_options[2],
                             background="#bcbcbc",
                             activebackground="#999999",
                             activeforeground="black",
                             height=1, width=15,
                             command=lambda: plot_option_chosen(plot_options[2]))
    plot_option3_rn.place(x=option_coordinates[0] + 65, y=option_coordinates[1])

# choose_plot()
