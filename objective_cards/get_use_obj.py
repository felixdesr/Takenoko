from tkinter import *

GAME_WIDTH = 1930
GAME_HEIGHT = 1000
SPEED = 50
SPACE_SIZE = 100
POLYGON_WIDTH = SPACE_SIZE
INITIAL_X = GAME_WIDTH / 2
INITIAL_Y = GAME_HEIGHT / 2

plots = ["green_triangle2", "green_straight2", "green_curve2", "green_diamond3", "yellow_green_diamond3",
         "yellow_triangle3", "yellow_straight3", "yellow_curve3", "yellow_diamond4", "pink_green_diamond4",
         "pink_triangle4", "pink_straight4", "pink_curve4", "pink_diamond5", "yellow_pink_diamond5"]

gardener = ["green_fertilizer3", "green_enclosure4", "green_watershed4", "green_none5", "green_4plots8",
            "yellow_fertilizer4", "yellow_enclosure5", "yellow_watershed5", "yellow_none6", "yellow_3plots7",
            "pink_fertilizer5", "pink_enclosure6", "pink_watershed6", "pink_none7", "pink_2plots6", ]

panda = ["green3", "green3", "green3", "green3", "green3", "yellow4", "yellow4", "yellow4", "yellow4",
         "pink5", "pink5", "pink5", "green_yellow_pink2", "green_yellow_pink2", "green_yellow_pink2"]

plots_mod = ["green_triangle2", "green_straight2", "green_curve2", "green_diamond3", "yellow_green_diamond3",
             "yellow_triangle3", "yellow_straight3", "yellow_curve3", "yellow_diamond4", "pink_green_diamond4",
             "pink_triangle4", "pink_straight4", "pink_curve4", "pink_diamond5", "yellow_pink_diamond5"]

gardener_mod = ["green_fertilizer3", "green_enclosure4", "green_watershed4", "green_none5", "green_4plots8",
                "yellow_fertilizer4", "yellow_enclosure5", "yellow_watershed5", "yellow_none6", "yellow_3plots7",
                "pink_fertilizer5", "pink_enclosure6", "pink_watershed6", "pink_none7", "pink_2plots6", ]

panda_mod = ["green3", "green3", "green3", "green3", "green3", "yellow4", "yellow4", "yellow4", "yellow4",
             "pink5", "pink5", "pink5", "green_yellow_pink2", "green_yellow_pink2", "green_yellow_pink2"]

obj_types_var = [plots_mod, gardener_mod, panda_mod]
obj_types_str = ["plots", "gardener", "panda"]

obj_dic = {
    "green_triangle2": "plots:\nGreen Triangle,\n3 Plots\n- 2 pts",
    "green_straight2": "plots:\nGreen Straight,\n3 Plots\n- 2 pts",
    "green_curve2": "plots:\nGreen Curve,\n3 Plots\n- 2 pts",
    "green_diamond3": "plots:\nGreen\nDiamond,\n4 Plots\n- 3 pts",
    "yellow_green_diamond3": "plots:\nYellow/Green\nDiamond,\n4 Plots\n- 4 pts",
    "yellow_triangle3": "plots:\nYellow Triangle,\n3 Plots\n- 3 pts",
    "yellow_straight3": "plots:\nYellow Straight,\n3 Plots\n- 3 pts",
    "yellow_curve3": "plots:\nYellow Curve,\n3 Plots\n- 3 pts",
    "yellow_diamond4": "plots:\nYellow\nDiamond,\n4 Plots\n- 4 pts",
    "pink_green_diamond4": "plots:\nPink/Green\nDiamond,\n4 Plots\n- 4 pts",
    "pink_triangle4": "plots:\nPink Triangle,\n3 Plots\n- 4 pts",
    "pink_straight4": "plots:\nPink Straight,\n3 Plots\n- 4 pts",
    "pink_curve4": "plots:\nPink Curve,\n3 Plots\n- 4 pts",
    "pink_diamond5": "plots:\nPink\nDiamond,\n4 Plots\n- 5 pts",
    "yellow_pink_diamond5": "plots:\nYellow/Pink\nDiamond,\n4 Plots\n- 5 pts",

    "green_fertilizer3": "gardener:\n4 Tall on Green\nFertilizer\n- 3 pts",
    "green_enclosure4": "gardener:\n4 Tall on Green\nEnclosure\n- 4 pts",
    "green_watershed4": "gardener:\n4 Tall on Green\nWatershed\n- 4 pts",
    "green_none5": "gardener:\n4 Tall on Green\nNO Impvmt\n- 5 pts",
    "green_4plots8": "gardener:\n3 Tall on\n4 Greens - 8 pts",
    "yellow_fertilizer4": "gardener:\n4 Tall on Yellow\nFertilizer\n- 4 pts",
    "yellow_enclosure5": "gardener:\n4 Tall on Yellow\nEnclosure\n- 5 pts",
    "yellow_watershed5": "gardener:\n4 Tall on Yellow\nWatershed\n- 5 pts",
    "yellow_none6": "gardener:\n4 Tall on Yellow\nNO Impvmt\n- 6 pts",
    "yellow_3plots7": "gardener:\n3 Tall on\n3 Yellows\n- 7 pts",
    "pink_fertilizer5": "gardener:\n4 Tall on Pink\nFertilizer\n- 5 pts",
    "pink_enclosure6": "gardener:\n4 Tall on Pink\nEnclosure\n- 6 pts",
    "pink_watershed6": "gardener:\n4 Tall on Pink\nWatershed\n- 6 pts",
    "pink_none7": "gardener:\n4 Tall on Pink\nNO Impvmt\n- 7 pts",
    "pink_2plots6": "gardener:\n3 Tall on\n2 Pinks - 6 pts",

    "green3": "panda:\n2 Green\n- 3 pts",
    "yellow4": "panda:\n2 Yellow\n- 4 pts",
    "pink5": "panda:\n2 Pink\n- 5 pts",
    "green_yellow_pink2": "panda:\n1 Green,\n1 Yellow,\n1 Pink\n- 2 pts"
}

obj_points = {
    "green_triangle2": 2,
    "green_straight2": 2,
    "green_curve2": 2,
    "green_diamond3": 3,
    "yellow_green_diamond3": 3,
    "yellow_triangle3": 3,
    "yellow_straight3": 3,
    "yellow_curve3": 3,
    "yellow_diamond4": 4,
    "pink_green_diamond4": 4,
    "pink_triangle4": 4,
    "pink_straight4": 4,
    "pink_curve4": 4,
    "pink_diamond5": 5,
    "yellow_pink_diamond5": 5,

    "green_fertilizer3": 3,
    "green_enclosure4": 4,
    "green_watershed4": 4,
    "green_none5": 5,
    "green_4plots8": 8,
    "yellow_fertilizer4": 4,
    "yellow_enclosure5": 5,
    "yellow_watershed5": 5,
    "yellow_none6": 6,
    "yellow_3plots7": 7,
    "pink_fertilizer5": 5,
    "pink_enclosure6": 6,
    "pink_watershed6": 6,
    "pink_none7": 7,
    "pink_2plots6": 6,

    "green3": 3,
    "yellow4": 4,
    "pink5": 5,
    "green_yellow_pink2": 2,
}

obj_created1 = []
obj_created2 = []
player1_pts = 0
player2_pts = 0
obj_desc1 = []
obj_desc2 = []


def get_obj():
    import random
    from main_package.game_interface import (obj1_desc1, obj1_desc2, obj1_desc3, obj1_desc4, obj1_desc5,
                                             obj2_desc1, obj2_desc2, obj2_desc3, obj2_desc4, obj2_desc5, actual_turn)
    from weather.actions import turn_rotation

    turn = int(actual_turn["text"])

    global panda_mod
    global gardener_mod
    global plots_mod
    obj_type_str = random.choice(obj_types_str)
    obj_type_index = obj_types_str.index(obj_type_str)
    obj_type_var = obj_types_var[obj_type_index]
    obj = random.choice(obj_type_var)

    if obj in panda_mod:
        panda_mod.remove(obj)
    elif obj in gardener_mod:
        gardener_mod.remove(obj)
    elif obj in plots_mod:
        plots_mod.remove(obj)

    if turn == 1:
        global obj_created1
        global obj_desc1
        obj_desc1 = [obj1_desc1, obj1_desc2, obj1_desc3, obj1_desc4, obj1_desc5]
        if len(obj_created1) == 0:
            obj1_desc1["text"] = obj_dic.get(obj)
            obj_created1.append(obj)
            turn_rotation("objective")

        elif len(obj_created1) == 1:
            obj1_desc2["text"] = obj_dic.get(obj)
            obj_created1.append(obj)
            turn_rotation("objective")

        elif len(obj_created1) == 2:
            obj1_desc3["text"] = obj_dic.get(obj)
            obj_created1.append(obj)
            turn_rotation("objective")

        elif len(obj_created1) == 3:
            obj1_desc4["text"] = obj_dic.get(obj)
            obj_created1.append(obj)
            turn_rotation("objective")

        elif len(obj_created1) == 4:
            obj1_desc5["text"] = obj_dic.get(obj)
            obj_created1.append(obj)
            turn_rotation("objective")

        elif len(obj_created1) == 5:
            print(f"Player {turn} has too many objective cards!")

    elif turn == 2:
        global obj_created2
        global obj_desc2
        obj_desc2 = [obj2_desc1, obj2_desc2, obj2_desc3, obj2_desc4, obj2_desc5]
        if len(obj_created2) == 0:
            obj2_desc1["text"] = obj_dic.get(obj)
            obj_created2.append(obj)
            turn_rotation("objective")

        elif len(obj_created2) == 1:
            obj2_desc2["text"] = obj_dic.get(obj)
            obj_created2.append(obj)
            turn_rotation("objective")

        elif len(obj_created2) == 2:
            obj2_desc3["text"] = obj_dic.get(obj)
            obj_created2.append(obj)
            turn_rotation("objective")

        elif len(obj_created2) == 3:
            obj2_desc4["text"] = obj_dic.get(obj)
            obj_created2.append(obj)
            turn_rotation("objective")

        elif len(obj_created2) == 4:
            obj2_desc5["text"] = obj_dic.get(obj)
            obj_created2.append(obj)
            turn_rotation("objective")

        elif len(obj_created2) == 5:
            print(f"Player {turn} has too many objective cards!")


obj1_use = "disabled"
obj2_use = "disabled"
obj_info = []
plots_selected = []
plot_list = []
# common_plot1 = []
# common_plot2 = []
obj1_completed = []
obj2_completed = []
last_turn1 = 0
last_turn2 = 0
panda_obj_completed1 = []
panda_obj_completed2 = []
last_turn_label = Label()


def complete_obj(btn_nb, plot_chose):
    from main_package.game_interface import (green_bamboo1, green_bamboo2, yellow_bamboo1, yellow_bamboo2,
                                             pink_bamboo1, pink_bamboo2, actual_turn)
    from plots.create_plot import every_adjacent_plots, dic_plot_color
    from plots.improvements import watershed_plots, enclosure_plots, fertilizer_plots
    from plots.bamboo import dic_plot_bamboo
    from main_package.main_file import window

    turn = int(actual_turn["text"])

    global obj_info
    global plot_list
    global obj1_completed
    global obj2_completed
    global panda_obj_completed1
    global panda_obj_completed2
    global player1_pts
    global player2_pts
    global last_turn_label
    global last_turn1
    global last_turn2
    if turn == 1 and len(obj_created1) != 0:
        # global obj_info
        if btn_nb != "None":
            obj_status = "uncompleted"
            obj_chosen = obj_created1[btn_nb - 1]
            if obj_chosen in panda:
                if obj_chosen.find("green") >= 0 > obj_chosen.find("yellow"):
                    if int(green_bamboo1["text"]) >= 2:
                        print("Objective completed!")
                        green_bamboo1["text"] = str(int(green_bamboo1["text"]) - 2)
                        obj_status = "completed"
                        obj1_completed.append(obj_chosen)
                        panda_obj_completed1.append(obj_chosen)
                elif obj_chosen.find("yellow") >= 0 > obj_chosen.find("green"):
                    if int(yellow_bamboo1["text"]) >= 2:
                        print("Objective completed!")
                        yellow_bamboo1["text"] = str(int(yellow_bamboo1["text"]) - 2)
                        obj_status = "completed"
                        obj1_completed.append(obj_chosen)
                        panda_obj_completed1.append(obj_chosen)
                elif obj_chosen.find("pink") >= 0 > obj_chosen.find("yellow"):
                    if int(pink_bamboo1["text"]) >= 2:
                        print("Objective completed!")
                        pink_bamboo1["text"] = str(int(pink_bamboo1["text"]) - 2)
                        obj_status = "completed"
                        obj1_completed.append(obj_chosen)
                        panda_obj_completed1.append(obj_chosen)
                elif obj_chosen.find("green") >= 0 and obj_chosen.find("yellow") >= 0:
                    if (int(green_bamboo1["text"]) >= 1 and int(yellow_bamboo1["text"]) >= 1 and
                            int(pink_bamboo1["text"]) >= 1):
                        print("Objective completed!")
                        obj1_completed.append(obj_chosen)
                        green_bamboo1["text"] = str(int(green_bamboo1["text"]) - 1)
                        yellow_bamboo1["text"] = str(int(yellow_bamboo1["text"]) - 1)
                        pink_bamboo1["text"] = str(int(pink_bamboo1["text"]) - 1)
                        obj_status = "completed"
                        panda_obj_completed1.append(obj_chosen)

            elif obj_chosen in plots:
                global obj1_use
                if plot_chose == "None":
                    obj1_use = "active"
                    obj_info = [btn_nb, obj_chosen]

                else:
                    print("Objective completed!")
                    obj_status = "completed"
                    obj_info = []
                    obj1_use = "disabled"
                    obj1_completed.append(obj_chosen)

            elif obj_chosen in gardener:
                if plot_chose == "None":
                    obj1_use = "active"
                    obj_info = [btn_nb, obj_chosen]

                else:
                    print("Objective completed!")
                    obj_status = "completed"
                    obj_info = []
                    obj1_use = "disabled"
                    obj1_completed.append(obj_chosen)

            if obj_status == "completed":
                global player1_pts
                player1_pts += int(obj_chosen[-1])
                obj_created1.remove(obj_chosen)
                print(f"player1_pts: {player1_pts}")
                # obj_count = len(obj_created1)
                if btn_nb == 5:
                    obj_desc1[4]["text"] = ""
                elif btn_nb == 4:
                    obj_desc1[3]["text"] = obj_desc1[4]["text"]
                    obj_desc1[4]["text"] = ""
                elif btn_nb == 3:
                    obj_desc1[2]["text"] = obj_desc1[3]["text"]
                    obj_desc1[3]["text"] = obj_desc1[4]["text"]
                    obj_desc1[4]["text"] = ""
                elif btn_nb == 2:
                    obj_desc1[1]["text"] = obj_desc1[2]["text"]
                    obj_desc1[2]["text"] = obj_desc1[3]["text"]
                    obj_desc1[3]["text"] = obj_desc1[4]["text"]
                    obj_desc1[4]["text"] = ""
                elif btn_nb == 1:
                    obj_desc1[0]["text"] = obj_desc1[1]["text"]
                    obj_desc1[1]["text"] = obj_desc1[2]["text"]
                    obj_desc1[2]["text"] = obj_desc1[3]["text"]
                    obj_desc1[3]["text"] = obj_desc1[4]["text"]
                    obj_desc1[4]["text"] = ""

        elif btn_nb == "None":
            obj_status = "uncompleted"
            # global plot_list
            if obj_info[1].find("triangle") >= 0:
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                dic_plot_color.get(plot_list[0])):
                            if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []

            elif obj_info[1].find("straight") >= 0:
                common_plot1 = []
                common_plot2 = []
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2])):
                        element = plot_list[0]
                        plot_list.remove(plot_list[0])
                        plot_list.insert(1, element)
                    elif (plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                          plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        element = plot_list[2]
                        plot_list.remove(plot_list[2])
                        plot_list.insert(1, element)

                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] not in every_adjacent_plots.get(plot_list[2])):
                        for plot in every_adjacent_plots.get(plot_list[0]):
                            if plot in every_adjacent_plots.get(plot_list[1]):
                                common_plot1.append(plot)
                        for plot in every_adjacent_plots.get(plot_list[1]):
                            if plot in every_adjacent_plots.get(plot_list[2]):
                                common_plot2.append(plot)
                        if common_plot1[0] not in common_plot2 and common_plot1[1] not in common_plot2:
                            if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                    dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                    dic_plot_color.get(plot_list[0])):
                                if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1].find("curve") >= 0:
                common_plot1 = []
                common_plot2 = []
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2])):
                        element = plot_list[0]
                        plot_list.remove(plot_list[0])
                        plot_list.insert(1, element)
                    elif (plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                          plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        element = plot_list[2]
                        plot_list.remove(plot_list[2])
                        plot_list.insert(1, element)

                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] not in every_adjacent_plots.get(plot_list[2])):
                        for plot in every_adjacent_plots.get(plot_list[0]):
                            if plot in every_adjacent_plots.get(plot_list[1]):
                                common_plot1.append(plot)
                        for plot in every_adjacent_plots.get(plot_list[1]):
                            if plot in every_adjacent_plots.get(plot_list[2]):
                                common_plot2.append(plot)
                        if common_plot1[0] in common_plot2 or common_plot1[1] in common_plot2:
                            if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                    dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                    dic_plot_color.get(plot_list[0])):
                                if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1].find("diamond") >= 0:
                middle_plots = []
                tip_plots = []
                if len(plot_list) < 4:
                    plot_list.append(plot_chose)
                if len(plot_list) == 4:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[0])
                    if (plot_list[1] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[1])
                    if (plot_list[2] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[2])
                    if (plot_list[3] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[3] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[3] in every_adjacent_plots.get(plot_list[2])):
                        middle_plots.append(plot_list[3])

                    for plot in plot_list:
                        if plot not in middle_plots:
                            tip_plots.append(plot)

                    if len(middle_plots) >= 2 and len(tip_plots) >= 2:
                        plot_list.clear()
                        plot_list.append(tip_plots[0])
                        plot_list.append(middle_plots[0])
                        plot_list.append(middle_plots[1])
                        plot_list.append(tip_plots[1])

                        if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                dic_plot_color.get(plot_list[2]) == dic_plot_color.get(plot_list[3])):
                            if (obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]) and
                                    obj_info[1].find("yellow") < 0.1 and obj_info[1].find("pink") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif (obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]) and
                                  obj_info[1].find("green") < 0.1 and obj_info[1].find("pink") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif (obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]) and
                                  obj_info[1].find("yellow") < 0.1 and obj_info[1].find("green") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []

                        elif (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                              dic_plot_color.get(plot_list[2]) == dic_plot_color.get(plot_list[3])):
                            if obj_info[1].find("green") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[2]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[2]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("green") >= 0 and obj_info[1].find("pink") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[2]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "pink" and
                                      dic_plot_color.get(plot_list[2]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("pink") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "pink" and
                                        dic_plot_color.get(plot_list[2]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[2]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

                        elif (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[2]) and
                              dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[3])):
                            if obj_info[1].find("green") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[1]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[1]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("green") >= 0 and obj_info[1].find("pink") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[1]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "pink" and
                                      dic_plot_color.get(plot_list[1]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("pink") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "pink" and
                                        dic_plot_color.get(plot_list[1]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[1]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1] in gardener:
                if obj_info[1].find("4plots") >= 0:
                    if len(plot_list) < 4:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 4:
                        if ("green" == dic_plot_color.get(plot_list[0]) and
                                "green" == dic_plot_color.get(plot_list[1]) and
                                "green" == dic_plot_color.get(plot_list[2]) and
                                "green" == dic_plot_color.get(plot_list[3])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[2])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[3])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                elif obj_info[1].find("3plots") >= 0:
                    if len(plot_list) < 3:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 3:
                        if ("yellow" == dic_plot_color.get(plot_list[0]) and
                                "yellow" == dic_plot_color.get(plot_list[1]) and
                                "yellow" == dic_plot_color.get(plot_list[2])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[2])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                elif obj_info[1].find("2plots") >= 0:
                    if len(plot_list) < 2:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 2:
                        if ("pink" == dic_plot_color.get(plot_list[0]) and
                                "pink" == dic_plot_color.get(plot_list[1])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []

                elif (obj_info[1].find("watershed") >= 0 and plot_chose in watershed_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("enclosure") >= 0 and plot_chose in enclosure_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("fertilizer") >= 0 and plot_chose in fertilizer_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("none") >= 0 and plot_chose not in watershed_plots and
                      plot_chose not in enclosure_plots and plot_chose not in fertilizer_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

    elif turn == 2 and len(obj_created2) != 0:
        # global obj_info
        if btn_nb != "None":
            obj_status = "uncompleted"
            obj_chosen = obj_created2[btn_nb - 1]
            if obj_chosen in panda:
                if obj_chosen.find("green") >= 0 > obj_chosen.find("yellow"):
                    if int(green_bamboo2["text"]) >= 2:
                        print("Objective completed!")
                        green_bamboo2["text"] = str(int(green_bamboo2["text"]) - 2)
                        obj_status = "completed"
                        obj2_completed.append(obj_chosen)
                        panda_obj_completed2.append(obj_chosen)
                elif obj_chosen.find("yellow") >= 0 > obj_chosen.find("green"):
                    if int(yellow_bamboo2["text"]) >= 2:
                        print("Objective completed!")
                        yellow_bamboo2["text"] = str(int(yellow_bamboo2["text"]) - 2)
                        obj_status = "completed"
                        obj2_completed.append(obj_chosen)
                        panda_obj_completed2.append(obj_chosen)
                elif obj_chosen.find("pink") >= 0 > obj_chosen.find("yellow"):
                    if int(pink_bamboo2["text"]) >= 2:
                        print("Objective completed!")
                        pink_bamboo2["text"] = str(int(pink_bamboo2["text"]) - 2)
                        obj_status = "completed"
                        obj2_completed.append(obj_chosen)
                        panda_obj_completed2.append(obj_chosen)
                elif obj_chosen.find("green") >= 0 and obj_chosen.find("yellow") >= 0:
                    if (int(green_bamboo2["text"]) >= 1 and int(yellow_bamboo2["text"]) >= 1 and
                            int(pink_bamboo2["text"]) >= 1):
                        print("Objective completed!")
                        green_bamboo2["text"] = str(int(green_bamboo2["text"]) - 1)
                        yellow_bamboo2["text"] = str(int(yellow_bamboo2["text"]) - 1)
                        pink_bamboo2["text"] = str(int(pink_bamboo2["text"]) - 1)
                        obj_status = "completed"
                        obj2_completed.append(obj_chosen)
                        panda_obj_completed2.append(obj_chosen)

            elif obj_chosen in plots:
                global obj2_use
                if plot_chose == "None":
                    obj2_use = "active"
                    obj_info = [btn_nb, obj_chosen]

                else:
                    print("Objective completed!")
                    obj_status = "completed"
                    obj_info = []
                    obj2_use = "disabled"
                    obj2_completed.append(obj_chosen)

            elif obj_chosen in gardener:
                if plot_chose == "None":
                    obj2_use = "active"
                    obj_info = [btn_nb, obj_chosen]

                else:
                    print("Objective completed!")
                    obj_status = "completed"
                    obj_info = []
                    obj2_use = "disabled"
                    obj2_completed.append(obj_chosen)

            if obj_status == "completed":
                global player2_pts
                player2_pts += int(obj_chosen[-1])
                obj_created2.remove(obj_chosen)
                print(f"player2_pts: {player2_pts}")
                # obj_count = len(obj_created1)
                if btn_nb == 5:
                    obj_desc2[4]["text"] = ""
                elif btn_nb == 4:
                    obj_desc2[3]["text"] = obj_desc2[4]["text"]
                    obj_desc2[4]["text"] = ""
                elif btn_nb == 3:
                    obj_desc2[2]["text"] = obj_desc2[3]["text"]
                    obj_desc2[3]["text"] = obj_desc2[4]["text"]
                    obj_desc2[4]["text"] = ""
                elif btn_nb == 2:
                    obj_desc2[1]["text"] = obj_desc2[2]["text"]
                    obj_desc2[2]["text"] = obj_desc2[3]["text"]
                    obj_desc2[3]["text"] = obj_desc2[4]["text"]
                    obj_desc2[4]["text"] = ""
                elif btn_nb == 1:
                    obj_desc2[0]["text"] = obj_desc2[1]["text"]
                    obj_desc2[1]["text"] = obj_desc2[2]["text"]
                    obj_desc2[2]["text"] = obj_desc2[3]["text"]
                    obj_desc2[3]["text"] = obj_desc2[4]["text"]
                    obj_desc2[4]["text"] = ""

        elif btn_nb == "None":
            obj_status = "uncompleted"
            # global plot_list
            if obj_info[1].find("triangle") >= 0:
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                dic_plot_color.get(plot_list[0])):
                            if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                complete_obj(obj_info[0], [])
                                plot_list = []

            elif obj_info[1].find("straight") >= 0:
                common_plot1 = []
                common_plot2 = []
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2])):
                        element = plot_list[0]
                        plot_list.remove(plot_list[0])
                        plot_list.insert(1, element)
                    elif (plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                          plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        element = plot_list[2]
                        plot_list.remove(plot_list[2])
                        plot_list.insert(1, element)

                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] not in every_adjacent_plots.get(plot_list[2])):
                        for plot in every_adjacent_plots.get(plot_list[0]):
                            if plot in every_adjacent_plots.get(plot_list[1]):
                                common_plot1.append(plot)
                        for plot in every_adjacent_plots.get(plot_list[1]):
                            if plot in every_adjacent_plots.get(plot_list[2]):
                                common_plot2.append(plot)
                        if common_plot1[0] not in common_plot2 and common_plot1[1] not in common_plot2:
                            if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                    dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                    dic_plot_color.get(plot_list[0])):
                                if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1].find("curve") >= 0:
                common_plot1 = []
                common_plot2 = []
                if len(plot_list) < 3:
                    plot_list.append(plot_chose)
                if len(plot_list) == 3:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2])):
                        element = plot_list[0]
                        plot_list.remove(plot_list[0])
                        plot_list.insert(1, element)
                    elif (plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                          plot_list[2] in every_adjacent_plots.get(plot_list[0])):
                        element = plot_list[2]
                        plot_list.remove(plot_list[2])
                        plot_list.insert(1, element)

                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] not in every_adjacent_plots.get(plot_list[2])):
                        for plot in every_adjacent_plots.get(plot_list[0]):
                            if plot in every_adjacent_plots.get(plot_list[1]):
                                common_plot1.append(plot)
                        for plot in every_adjacent_plots.get(plot_list[1]):
                            if plot in every_adjacent_plots.get(plot_list[2]):
                                common_plot2.append(plot)
                        if common_plot1[0] in common_plot2 or common_plot1[1] in common_plot2:
                            if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                    dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                    dic_plot_color.get(plot_list[0])):
                                if obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1].find("diamond") >= 0:
                middle_plots = []
                tip_plots = []
                if len(plot_list) < 4:
                    plot_list.append(plot_chose)
                if len(plot_list) == 4:
                    if (plot_list[0] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[0] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[0])
                    if (plot_list[1] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[2]) and
                            plot_list[1] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[1])
                    if (plot_list[2] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[2] in every_adjacent_plots.get(plot_list[3])):
                        middle_plots.append(plot_list[2])
                    if (plot_list[3] in every_adjacent_plots.get(plot_list[0]) and
                            plot_list[3] in every_adjacent_plots.get(plot_list[1]) and
                            plot_list[3] in every_adjacent_plots.get(plot_list[2])):
                        middle_plots.append(plot_list[3])

                    for plot in plot_list:
                        if plot not in middle_plots:
                            tip_plots.append(plot)

                    if len(middle_plots) >= 2 and len(tip_plots) >= 2:
                        plot_list.clear()
                        plot_list.append(tip_plots[0])
                        plot_list.append(middle_plots[0])
                        plot_list.append(middle_plots[1])
                        plot_list.append(tip_plots[1])

                        if (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                                dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[2]) and
                                dic_plot_color.get(plot_list[2]) == dic_plot_color.get(plot_list[3])):
                            if (obj_info[1].find("green") >= 0 and "green" == dic_plot_color.get(plot_list[0]) and
                                    obj_info[1].find("yellow") < 0.1 and obj_info[1].find("pink") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif (obj_info[1].find("yellow") >= 0 and "yellow" == dic_plot_color.get(plot_list[0]) and
                                  obj_info[1].find("green") < 0.1 and obj_info[1].find("pink") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                            elif (obj_info[1].find("pink") >= 0 and "pink" == dic_plot_color.get(plot_list[0]) and
                                  obj_info[1].find("yellow") < 0.1 and obj_info[1].find("green") < 0.1):
                                complete_obj(obj_info[0], [])
                                plot_list = []

                        elif (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[1]) and
                              dic_plot_color.get(plot_list[2]) == dic_plot_color.get(plot_list[3])):
                            if obj_info[1].find("green") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[2]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[2]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("green") >= 0 and obj_info[1].find("pink") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[2]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "pink" and
                                      dic_plot_color.get(plot_list[2]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("pink") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "pink" and
                                        dic_plot_color.get(plot_list[2]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[2]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

                        elif (dic_plot_color.get(plot_list[0]) == dic_plot_color.get(plot_list[2]) and
                              dic_plot_color.get(plot_list[1]) == dic_plot_color.get(plot_list[3])):
                            if obj_info[1].find("green") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[1]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[1]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("green") >= 0 and obj_info[1].find("pink") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "green" and
                                        dic_plot_color.get(plot_list[1]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "pink" and
                                      dic_plot_color.get(plot_list[1]) == "green"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                            elif obj_info[1].find("pink") >= 0 and obj_info[1].find("yellow") >= 0:
                                if (dic_plot_color.get(plot_list[0]) == "pink" and
                                        dic_plot_color.get(plot_list[1]) == "yellow"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []
                                elif (dic_plot_color.get(plot_list[0]) == "yellow" and
                                      dic_plot_color.get(plot_list[1]) == "pink"):
                                    complete_obj(obj_info[0], [])
                                    plot_list = []

            elif obj_info[1] in gardener:
                if obj_info[1].find("4plots") >= 0:
                    if len(plot_list) < 4:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 4:
                        if ("green" == dic_plot_color.get(plot_list[0]) and
                                "green" == dic_plot_color.get(plot_list[1]) and
                                "green" == dic_plot_color.get(plot_list[2]) and
                                "green" == dic_plot_color.get(plot_list[3])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[2])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[3])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                elif obj_info[1].find("3plots") >= 0:
                    if len(plot_list) < 3:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 3:
                        if ("yellow" == dic_plot_color.get(plot_list[0]) and
                                "yellow" == dic_plot_color.get(plot_list[1]) and
                                "yellow" == dic_plot_color.get(plot_list[2])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[2])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []
                elif obj_info[1].find("2plots") >= 0:
                    if len(plot_list) < 2:
                        plot_list.append(plot_chose)
                    if len(plot_list) == 2:
                        if ("pink" == dic_plot_color.get(plot_list[0]) and
                                "pink" == dic_plot_color.get(plot_list[1])):
                            if (int(dic_plot_bamboo.get(plot_list[0])["text"]) >= 3 and
                                    int(dic_plot_bamboo.get(plot_list[1])["text"]) >= 3):
                                complete_obj(obj_info[0], [])
                                plot_list = []

                elif (obj_info[1].find("watershed") >= 0 and plot_chose in watershed_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("enclosure") >= 0 and plot_chose in enclosure_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("fertilizer") >= 0 and plot_chose in fertilizer_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

                elif (obj_info[1].find("none") >= 0 and plot_chose not in watershed_plots and
                      plot_chose not in enclosure_plots and plot_chose not in fertilizer_plots and
                      int(dic_plot_bamboo.get(plot_chose)["text"]) == 4):
                    if obj_info[1].find("green") >= 0 and dic_plot_color.get(plot_chose) == "green":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("yellow") >= 0 and dic_plot_color.get(plot_chose) == "yellow":
                        complete_obj(obj_info[0], [])
                        plot_list = []
                    elif obj_info[1].find("pink") >= 0 and dic_plot_color.get(plot_chose) == "pink":
                        complete_obj(obj_info[0], [])
                        plot_list = []

    if len(obj1_completed) >= 9 and last_turn1 == 0 and last_turn2 == 0:
        last_turn1 = 1

        last_turn_label = Label(window, text="Last turn for Player 1",
                                font=("Helvetica", 25), background="beige", anchor="center")
        last_turn_label.place(relx=0.5, y=52, anchor="center")
        player1_pts += 2

    elif len(obj2_completed) >= 9 and last_turn1 == 0 and last_turn2 == 0:
        last_turn2 = 1

        last_turn_label = Label(window, text="Last turn for Player 2",
                                font=("Helvetica", 25), background="beige", anchor="center")
        last_turn_label.place(relx=0.5, y=52, anchor="center")
        player2_pts += 2
