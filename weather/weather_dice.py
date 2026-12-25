from tkinter import *

conditions = ["Sun", "Rain", "Wind", "Storm", "Cloud", "?"]

stable_conditions = ["Sun", "Rain", "Wind", "Storm", "Cloud", "?"]

conditions_dic = {
    "Sun": "red",
    "Rain": "blue",
    "Wind": "grey",
    "Storm": "yellow",
    "Cloud": "purple",
    "?": "black"
}

condition = ""

rain_use = "disabled"
sun_myst_btn = Button()
rain_myst_btn = Button()
wind_myst_btn = Button()
storm_myst_btn = Button()
cloud_myst_btn = Button()


def roll_dice(chosen_plot):
    import random
    from main_package.game_interface import (draw_plot_btn, irrigation_channel_btn, gardener_btn, panda_btn,
                                             get_obj_btn, weather, roll, impvmt_watershed_btn, impvmt_enclosure_btn,
                                             impvmt_fertilizer_btn)
    from main_package.game_interface import actual_turn
    from plots.bamboo import dic_plot_bamboo
    from plots.improvements import fertilizer_plots
    from plots.create_plot import plots_created
    from main_package.main_file import window, canvas

    turn = int(actual_turn["text"])

    global conditions
    global condition
    global sun_myst_btn
    global rain_myst_btn
    global wind_myst_btn
    global storm_myst_btn
    global cloud_myst_btn
    if chosen_plot == "None" or chosen_plot in stable_conditions:
        if len(plots_created) < 2:
            conditions = ["Sun", "Wind", "Storm", "Cloud"]
        elif len(plots_created) > 1:
            conditions = ["Sun", "Rain", "Wind", "Storm", "Cloud", "?"]

        if chosen_plot not in stable_conditions:
            condition = random.choice(conditions)
            weather["text"] = condition
            weather["foreground"] = conditions_dic.get(condition)
            weather["font"] = 15
            weather.place(x=1470, y=125)
            print(f"Weather: {condition}")

        if chosen_plot in stable_conditions:
            condition = chosen_plot
            print(f"New weather: {condition}")

            sun_myst_btn.destroy()
            rain_myst_btn.destroy()
            wind_myst_btn.destroy()
            storm_myst_btn.destroy()
            cloud_myst_btn.destroy()

            canvas.update()

        draw_plot_btn["state"] = ACTIVE
        irrigation_channel_btn["state"] = ACTIVE
        gardener_btn["state"] = ACTIVE
        panda_btn["state"] = ACTIVE
        get_obj_btn["state"] = ACTIVE

        roll["state"] = DISABLED

    if condition == "Rain":
        global rain_use
        if chosen_plot == "None" or chosen_plot == "Rain":
            rain_use = "active"
            draw_plot_btn["state"] = DISABLED
            irrigation_channel_btn["state"] = DISABLED
            gardener_btn["state"] = DISABLED
            panda_btn["state"] = DISABLED
            get_obj_btn["state"] = DISABLED
        elif chosen_plot in plots_created:
            if chosen_plot not in fertilizer_plots:
                if int(dic_plot_bamboo.get(chosen_plot)["text"]) < 4:
                    dic_plot_bamboo.get(chosen_plot)["text"] = str(int(dic_plot_bamboo.get(chosen_plot)["text"]) + 1)
                    draw_plot_btn["state"] = ACTIVE
                    irrigation_channel_btn["state"] = ACTIVE
                    gardener_btn["state"] = ACTIVE
                    panda_btn["state"] = ACTIVE
                    get_obj_btn["state"] = ACTIVE
            elif chosen_plot in fertilizer_plots:
                if int(dic_plot_bamboo.get(chosen_plot)["text"]) < 3:
                    dic_plot_bamboo.get(chosen_plot)["text"] = str(int(dic_plot_bamboo.get(chosen_plot)["text"]) + 2)
                    draw_plot_btn["state"] = ACTIVE
                    irrigation_channel_btn["state"] = ACTIVE
                    gardener_btn["state"] = ACTIVE
                    panda_btn["state"] = ACTIVE
                    get_obj_btn["state"] = ACTIVE
                elif int(dic_plot_bamboo.get(chosen_plot)["text"]) == 3:
                    dic_plot_bamboo.get(chosen_plot)["text"] = str(int(dic_plot_bamboo.get(chosen_plot)["text"]) + 1)
                    draw_plot_btn["state"] = ACTIVE
                    irrigation_channel_btn["state"] = ACTIVE
                    gardener_btn["state"] = ACTIVE
                    panda_btn["state"] = ACTIVE
                    get_obj_btn["state"] = ACTIVE

    elif condition == "Cloud":
        impvmt_watershed_btn["state"] = ACTIVE
        impvmt_enclosure_btn["state"] = ACTIVE
        impvmt_fertilizer_btn["state"] = ACTIVE

    elif condition == "?":

        # global sun_myst_btn
        sun_myst_btn = Button(window,
                              text="Sun",
                              background="#bcbcbc",
                              activebackground="#999999",
                              foreground="red",
                              activeforeground="red",
                              height=1, width=9,
                              command=lambda: roll_dice("Sun"))
        sun_myst_btn.place(x=640, y=50)

        # global rain_myst_btn
        rain_myst_btn = Button(window,
                               text="Rain",
                               background="#bcbcbc",
                               activebackground="#999999",
                               foreground="blue",
                               activeforeground="blue",
                               height=1, width=9,
                               command=lambda: roll_dice("Rain"))
        rain_myst_btn.place(x=785, y=50)

        # global wind_myst_btn
        wind_myst_btn = Button(window,
                               text="Wind",
                               background="#bcbcbc",
                               activebackground="#999999",
                               foreground="black",
                               activeforeground="black",
                               height=1, width=9,
                               anchor="center",
                               command=lambda: roll_dice("Wind"))
        wind_myst_btn.place(relx=0.5, y=62, anchor="center")

        # global storm_myst_btn
        storm_myst_btn = Button(window,
                                text="Storm",
                                background="#bcbcbc",
                                activebackground="#999999",
                                foreground="yellow",
                                activeforeground="yellow",
                                height=1, width=9,
                                command=lambda: roll_dice("Storm"))
        storm_myst_btn.place(x=1060, y=50)

        # global cloud_myst_btn
        cloud_myst_btn = Button(window,
                                text="Cloud",
                                background="#bcbcbc",
                                activebackground="#999999",
                                foreground="purple",
                                activeforeground="purple",
                                height=1, width=9,
                                command=lambda: roll_dice("Cloud"))
        cloud_myst_btn.place(x=1205, y=50)

        draw_plot_btn["state"] = DISABLED
        irrigation_channel_btn["state"] = DISABLED
        gardener_btn["state"] = DISABLED
        panda_btn["state"] = DISABLED
        get_obj_btn["state"] = DISABLED
