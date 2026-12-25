from tkinter import *
from main_package.game_interface import (actual_turn, draw_plot_btn, irrigation_channel_btn, gardener_btn, panda_btn,
                                         get_obj_btn)

every_actions = ["plots", "irrig_channel", "gardener", "panda", "objective"]
actions_completed = []

dic_action_btns = {
    "plots": draw_plot_btn,
    "irrig_channel": irrigation_channel_btn,
    "gardener": gardener_btn,
    "panda": panda_btn,
    "objective": get_obj_btn
}

storm_use = 0
cloud_use = 0

if actual_turn["text"] == "":
    turn = 1
else:
    turn = int(actual_turn["text"])

actual_last_turn1 = 0
actual_last_turn2 = 0


def turn_rotation(action):
    from main_package.game_interface import (use_irrigation1_btn, use_irrigation2_btn, draw_plot_btn, end_turn,
                                             irrigation_channel_btn, gardener_btn, panda_btn, get_obj_btn, actual_turn,
                                             roll, obj1_btn1, obj1_btn2, obj1_btn3, obj1_btn4, obj1_btn5,
                                             obj2_btn1, obj2_btn2, obj2_btn3, obj2_btn4, obj2_btn5, turn_oval,
                                             impvmt_watershed_btn, impvmt_enclosure_btn, impvmt_fertilizer_btn)
    from weather.weather_dice import condition
    from main_package.main_file import canvas, window
    from objective_cards.get_use_obj import (last_turn1, last_turn2, player1_pts, player2_pts,
                                             panda_obj_completed1, panda_obj_completed2)
    from objective_cards.get_use_obj import last_turn_label
    from objective_cards.get_use_obj import obj1_completed, obj2_completed

    global turn
    global actions_completed
    global storm_use
    global cloud_use
    global actual_last_turn1
    global actual_last_turn2
    turn = int(actual_turn["text"])
    if turn == 1 and actual_last_turn2 != 1:
        if action != "None":
            actions_completed.append(action)
            use_irrigation2_btn["state"] = DISABLED
            if len(actions_completed) == 1 and condition == "Storm" and action == "panda" and storm_use == 0:
                actions_completed.remove("panda")
                storm_use = 1

            elif len(actions_completed) == 1 and condition == "Cloud" and action == "impvmt" and cloud_use == 0:
                actions_completed.remove("impvmt")
                cloud_use = 1
                impvmt_watershed_btn["state"] = DISABLED
                impvmt_enclosure_btn["state"] = DISABLED
                impvmt_fertilizer_btn["state"] = DISABLED

            elif len(actions_completed) == 1 and condition != "Wind":
                if action == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif action == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif action == "gardener":
                    gardener_btn["state"] = DISABLED
                elif action == "panda":
                    panda_btn["state"] = DISABLED
                elif action == "objective":
                    get_obj_btn["state"] = DISABLED
                storm_use = 0
                cloud_use = 0
                impvmt_watershed_btn["state"] = DISABLED
                impvmt_enclosure_btn["state"] = DISABLED
                impvmt_fertilizer_btn["state"] = DISABLED

            elif len(actions_completed) == 2 and condition == "Sun":
                if actions_completed[0] == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif actions_completed[0] == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif actions_completed[0] == "gardener":
                    gardener_btn["state"] = DISABLED
                elif actions_completed[0] == "panda":
                    panda_btn["state"] = DISABLED
                elif actions_completed[0] == "objective":
                    get_obj_btn["state"] = DISABLED
                if action == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif action == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif action == "gardener":
                    gardener_btn["state"] = DISABLED
                elif action == "panda":
                    panda_btn["state"] = DISABLED
                elif action == "objective":
                    get_obj_btn["state"] = DISABLED
            elif len(actions_completed) == 3 and condition == "Sun":
                draw_plot_btn["state"] = DISABLED
                irrigation_channel_btn["state"] = DISABLED
                gardener_btn["state"] = DISABLED
                panda_btn["state"] = DISABLED
                get_obj_btn["state"] = DISABLED
                end_turn["state"] = ACTIVE

            elif len(actions_completed) == 2:
                draw_plot_btn["state"] = DISABLED
                irrigation_channel_btn["state"] = DISABLED
                gardener_btn["state"] = DISABLED
                panda_btn["state"] = DISABLED
                get_obj_btn["state"] = DISABLED
                end_turn["state"] = ACTIVE

        elif action == "None":
            actual_turn["text"] = str(2)
            actions_completed = []
            use_irrigation2_btn["state"] = ACTIVE
            end_turn["state"] = DISABLED

            roll["state"] = ACTIVE

            obj1_btn1["state"] = DISABLED
            obj1_btn2["state"] = DISABLED
            obj1_btn3["state"] = DISABLED
            obj1_btn4["state"] = DISABLED
            obj1_btn5["state"] = DISABLED
            obj2_btn1["state"] = ACTIVE
            obj2_btn2["state"] = ACTIVE
            obj2_btn3["state"] = ACTIVE
            obj2_btn4["state"] = ACTIVE
            obj2_btn5["state"] = ACTIVE

            canvas.move(turn_oval, 1370, 0)

            if last_turn2 == 1:
                actual_last_turn2 = 1

            if last_turn1 == 1:
                last_turn_label.destroy()

    if actual_last_turn2 == 1:
        points1_label = Label(window, text=f"Player 1: {player1_pts}pts", font=("Helvetica", 25),
                              background="beige")
        points1_label.place(x=700, y=50)

        points2_label = Label(window, text=f"Player 2: {player2_pts}pts", font=("Helvetica", 25),
                              background="beige")
        points2_label.place(x=1020, y=50)

        if player1_pts > player2_pts:
            points1_label.destroy()
            points2_label.destroy()
            winner_statement = Label(window, text=f"Player 1 wins ({player1_pts}pts : {player2_pts}pts)",
                                     font=("Helvetica", 25), background="beige", anchor="center")
            winner_statement.place(relx=0.5, y=52, anchor="center")
        elif player2_pts > player1_pts:
            points1_label.destroy()
            points2_label.destroy()
            winner_statement = Label(window, text=f"Player 2 wins ({player2_pts}pts : {player1_pts}pts)",
                                     font=("Helvetica", 25), background="beige", anchor="center")
            winner_statement.place(relx=0.5, y=52, anchor="center")
        elif player1_pts == player2_pts:
            points1_label.destroy()
            points2_label.destroy()
            if len(panda_obj_completed1) > len(panda_obj_completed2):
                winner_statement = Label(window, text=f"Player 1 wins ({player1_pts}pts : {player2_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")
            elif len(panda_obj_completed2) > len(panda_obj_completed1):
                winner_statement = Label(window, text=f"Player 2 wins ({player2_pts}pts : {player1_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")
            elif len(panda_obj_completed1) == len(panda_obj_completed2):
                winner_statement = Label(window, text=f"Both players win! ({player1_pts}pts : {player2_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")

        print(f"Player 1: {player1_pts}, Obj: {obj1_completed}\nPlayer 2: {player2_pts}, Obj: {obj2_completed}")

    elif turn == 2 and actual_last_turn1 != 1:
        if action != "None":
            actions_completed.append(action)
            use_irrigation1_btn["state"] = DISABLED
            if len(actions_completed) == 1 and condition == "Storm" and action == "panda" and storm_use == 0:
                actions_completed.remove("panda")
                storm_use = 1

            elif len(actions_completed) == 1 and condition == "Cloud" and action == "impvmt" and cloud_use == 0:
                actions_completed.remove("impvmt")
                cloud_use = 1
                impvmt_watershed_btn["state"] = DISABLED
                impvmt_enclosure_btn["state"] = DISABLED
                impvmt_fertilizer_btn["state"] = DISABLED

            elif len(actions_completed) == 1 and condition != "Wind":
                if action == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif action == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif action == "gardener":
                    gardener_btn["state"] = DISABLED
                elif action == "panda":
                    panda_btn["state"] = DISABLED
                elif action == "objective":
                    get_obj_btn["state"] = DISABLED
                storm_use = 0
                cloud_use = 0

            elif len(actions_completed) == 2 and condition == "Sun":
                if actions_completed[0] == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif actions_completed[0] == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif actions_completed[0] == "gardener":
                    gardener_btn["state"] = DISABLED
                elif actions_completed[0] == "panda":
                    panda_btn["state"] = DISABLED
                elif actions_completed[0] == "objective":
                    get_obj_btn["state"] = DISABLED
                if action == "plots":
                    draw_plot_btn["state"] = DISABLED
                elif action == "irrig_channel":
                    irrigation_channel_btn["state"] = DISABLED
                elif action == "gardener":
                    gardener_btn["state"] = DISABLED
                elif action == "panda":
                    panda_btn["state"] = DISABLED
                elif action == "objective":
                    get_obj_btn["state"] = DISABLED
            elif len(actions_completed) == 3 and condition == "Sun":
                draw_plot_btn["state"] = DISABLED
                irrigation_channel_btn["state"] = DISABLED
                gardener_btn["state"] = DISABLED
                panda_btn["state"] = DISABLED
                get_obj_btn["state"] = DISABLED
                end_turn["state"] = ACTIVE

            elif len(actions_completed) == 2:
                draw_plot_btn["state"] = DISABLED
                irrigation_channel_btn["state"] = DISABLED
                gardener_btn["state"] = DISABLED
                panda_btn["state"] = DISABLED
                get_obj_btn["state"] = DISABLED
                end_turn["state"] = ACTIVE

        elif action == "None":
            actual_turn["text"] = str(1)
            actions_completed = []
            use_irrigation1_btn["state"] = ACTIVE
            end_turn["state"] = DISABLED

            roll["state"] = ACTIVE

            obj1_btn1["state"] = ACTIVE
            obj1_btn2["state"] = ACTIVE
            obj1_btn3["state"] = ACTIVE
            obj1_btn4["state"] = ACTIVE
            obj1_btn5["state"] = ACTIVE
            obj2_btn1["state"] = DISABLED
            obj2_btn2["state"] = DISABLED
            obj2_btn3["state"] = DISABLED
            obj2_btn4["state"] = DISABLED
            obj2_btn5["state"] = DISABLED

            canvas.move(turn_oval, -1370, 0)

            if last_turn1 == 1:
                actual_last_turn1 = 1

            if last_turn2 == 1:
                last_turn_label.destroy()

    if actual_last_turn1 == 1:
        points1_label = Label(window, text=f"Player 1: {player1_pts}pts", font=("Helvetica", 25),
                              background="beige")
        points1_label.place(x=700, y=50)

        points2_label = Label(window, text=f"Player 2: {player2_pts}pts", font=("Helvetica", 25),
                              background="beige")
        points2_label.place(x=1020, y=50)

        if player1_pts > player2_pts:
            points1_label.destroy()
            points2_label.destroy()
            winner_statement = Label(window, text=f"Player 1 wins ({player1_pts}pts : {player2_pts}pts)",
                                     font=("Helvetica", 25), background="beige", anchor="center")
            winner_statement.place(relx=0.5, y=52, anchor="center")
        elif player2_pts > player1_pts:
            points1_label.destroy()
            points2_label.destroy()
            winner_statement = Label(window, text=f"Player 2 wins ({player2_pts}pts : {player1_pts}pts)",
                                     font=("Helvetica", 25), background="beige", anchor="center")
            winner_statement.place(relx=0.5, y=52, anchor="center")
        elif player1_pts == player2_pts:
            points1_label.destroy()
            points2_label.destroy()
            if len(panda_obj_completed1) > len(panda_obj_completed2):
                winner_statement = Label(window, text=f"Player 1 wins ({player1_pts}pts : {player2_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")
            elif len(panda_obj_completed2) > len(panda_obj_completed1):
                winner_statement = Label(window, text=f"Player 2 wins ({player2_pts}pts : {player1_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")
            elif len(panda_obj_completed1) == len(panda_obj_completed2):
                winner_statement = Label(window, text=f"Both players win! ({player1_pts}pts : {player2_pts}pts)",
                                         font=("Helvetica", 25), background="beige", anchor="center")
                winner_statement.place(relx=0.5, y=52, anchor="center")

        print(f"Player 1: {player1_pts}, Obj: {obj1_completed}\nPlayer 2: {player2_pts}, Obj: {obj2_completed}")
