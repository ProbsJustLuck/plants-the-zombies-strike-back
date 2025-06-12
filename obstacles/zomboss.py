# A utility file for the yellowboss boss.

import pygame
from random import randint

import constants
import state
import assets
import obstacles.main as obs
import render


def typewrite(query: list, skipped: bool) -> bool:
    """
    Handle all typewriter requests.

    Increments a counter to display characters and blits them on screen automatically

    Args:
        query (list[emotion, line1, line2, line3]): A list of queries to handle.\n
            emotion: The emotion to play for the boss\n
            line1: The first line of dialogue to display\n
            line2: The second line to display\n
            line3: The third line of dialogue to display\n
        skipped (bool): Whether or not to skip the animation and display the text directly
    
    Returns:
        bool: Whether or not the typewriter has finished writing all dialogue in the current query
    """

    if state.tw_counter == 0:
        num = randint(0, len(assets.zomboss_audio) - 1)
        assets.zomboss_audio[num].play()
        assets.zomboss_audio[num].fadeout(1000)

    # Blit the sprite (for the text, title, and mr zomboss)
    assets.screen.blit(assets.zomboss_sprite[query[0]],assets.zomboss_sprite[query[0]].get_rect(bottomleft = (600, 450)))
    assets.screen.blit(assets.text_box, assets.text_box.get_rect(bottomleft = (70, 395)))
    assets.screen.blit(assets.zomboss_title, assets.zomboss_title.get_rect(bottomleft = (100, 333)))
    if state.tw_continue: assets.screen.blit(assets.continue_text, assets.continue_text.get_rect(bottomright = (560, 387)))

    if skipped:
        # First message
        assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render(query[1], False, "Black"), 1)
        assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))

        # Second message
        if 2 < len(query):
            assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render(query[2], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))

        # Third message
        if 3 < len(query):
            assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render(query[3], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_3, assets.typerwriter_3.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_3_HEIGHT)))
        
        return True
    
    if state.paused:
        if state.tw_active_message == 0:
            assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render(query[1][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))
        elif state.tw_active_message == 1:
            assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render(query[1], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))

            assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render(query[2][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))
        elif state.tw_active_message == 2:
            assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render(query[1], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))

            assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render(query[2], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))

            assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render(query[3][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
            assets.screen.blit(assets.typerwriter_3, assets.typerwriter_3.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_3_HEIGHT)))
        return state.tw_done

    if state.tw_active_message == 0 and not state.tw_done:
        if state.tw_counter == 0:
            assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)
            assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)
            assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)

        if state.tw_counter < constants.TYPEWRITER_SPEED * len(query[1]):
            state.tw_counter += 1
        elif state.tw_counter >= constants.TYPEWRITER_SPEED*len(query[1]):
            if 2 < len(query): 
                state.tw_active_message += 1
                state.tw_counter = 0
                assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))

                return False
            else: 
                assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))          

                return True

        assets.typerwriter_1 = pygame.transform.scale_by(assets.scaling_font.render(query[1][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
    elif state.tw_active_message == 1  and not state.tw_done:
        if state.tw_counter == 0:
            assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)
            assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)

        if state.tw_counter < constants.TYPEWRITER_SPEED * len(query[2]):
            state.tw_counter += 1
        elif state.tw_counter >= constants.TYPEWRITER_SPEED*len(query[2]):
            if 3 < len(query): 
                state.tw_active_message += 1
                state.tw_counter = 0
                assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))
                assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))

                return False
            else:
                assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))
                assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))

                return True

        assets.typerwriter_2 = pygame.transform.scale_by(assets.scaling_font.render(query[2][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
    elif state.tw_active_message == 2  and not state.tw_done:
        if state.tw_counter == 0:
            assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render("", False, "Black"), 1)

        if state.tw_counter < constants.TYPEWRITER_SPEED * len(query[3]):
            state.tw_counter += 1
        elif state.tw_counter >= constants.TYPEWRITER_SPEED*len(query[3]):
            assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))
            assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))
            assets.screen.blit(assets.typerwriter_3, assets.typerwriter_3.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_3_HEIGHT)))

            return True

        assets.typerwriter_3 = pygame.transform.scale_by(assets.scaling_font.render(query[3][:state.tw_counter//constants.TYPEWRITER_SPEED], False, "Black"), 1)
    
    assets.screen.blit(assets.typerwriter_1, assets.typerwriter_1.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_1_HEIGHT)))
    if 2 < len(query): assets.screen.blit(assets.typerwriter_2, assets.typerwriter_2.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_2_HEIGHT)))
    if 3 < len(query): assets.screen.blit(assets.typerwriter_3, assets.typerwriter_3.get_rect(bottomleft = (100, constants.TYPEWRITER_LINE_3_HEIGHT)))
    
    return state.tw_done


def query(emotion: str, line1: str, line2: str = "", line3: str = "") -> None:
    """
    Adds a query to the typewriter, which is automatically displayed.

    Args:
        emotion (str): What emotion for the boss to display. Can be anger, confusion, happiness, idle, sadness, or terror.
        line1 (str): The first line to display.
        line2 (str, optional): The second line to display.
        line3 (str, optional): The third line to display.

    Returns:
        None
    """
    if line2 == "":
        state.tw_queries.append([emotion, line1])
    elif line3 == "":
        state.tw_queries.append([emotion, line1, line2])
    else:
        state.tw_queries.append([emotion, line1, line2, line3])


def check_stage(score: int) -> None:
    """
    A handler to check the current stage via thresholds and the current score.

    Args:
        score (int): The current score (in tenths of a second)

    Returns:
        None
    """

    # Handle intro text
    if state.score_thresholds == "normal":
        if 20 <= score <= 80:
            surf = render.add_background_to_text(render.create_text("Press " + str(pygame.key.name(state.keys["jump"]).upper()) + " to jump over obstacles!", "Black", 40), "#CFE7FF", 9)
            assets.screen.blit(surf, surf.get_rect(center = (400, 160)))
        elif 120 <= score <= 180:
            # Manually add bg because i cba to rewrite the entire func and its 2 lines not 1
            surf = pygame.Surface((500, 60))
            surf.fill("#CFE7FF")
            assets.screen.blit(surf, surf.get_rect(center = (400, 170)))

            render.draw_text(400, 160, "Good job!", "Black", 40)
            render.draw_text(400, 180, "Keep avoiding obstacles to gain score!", "Black", 40)
        elif 900 <= score <= 960:
            surf = render.add_background_to_text(render.create_text("Powerups may now spawn randomly!", "Black", 40), "#CFE7FF", 9)
            assets.screen.blit(surf, surf.get_rect(center = (400, 160)))
    elif state.score_thresholds == "easy":
        if 10 <= score <= 60:
            surf = render.add_background_to_text(render.create_text("Press " + str(pygame.key.name(state.keys["jump"]).upper()) + " to jump over obstacles!", "Black", 40), "#CFE7FF", 9)
            assets.screen.blit(surf, surf.get_rect(center = (400, 160)))
        elif 240 <= score <= 300:
            surf = render.add_background_to_text(render.create_text("Powerups may now spawn randomly!", "Black", 40), "#CFE7FF", 9)
            assets.screen.blit(surf, surf.get_rect(center = (400, 160)))
    if state.current_stage < state.max_stage and score >= constants.STAGE_THRESHOLDS[state.current_stage] - 30:
        assets.timers["next_obstacle_spawn"] = 0
        for i in range(len(state.obstacle_rect_list) - 1, -1, -1):
            if state.obstacle_rect_list[i][0].x > 800:
                obs.reset_obstacles(state.obstacle_rect_list[i][1], 2)
                state.obstacle_rect_list.pop(i)
    if state.current_stage < state.max_stage and score >= constants.STAGE_THRESHOLDS[state.current_stage]:
        advance_stage(state.current_stage)
        state.current_stage += 1


def advance_stage(stage_number: int) -> None:
    """
    Perform actions when the stage number changes.

    Args:
        stage_number (int): The current stage number of the game.

    Returns:
        None
    """

    if stage_number == 0:
        query("idle", "Hmm, what is this?", "A lone " + str(state.current_skin) + ", who thinks they can stop me?")
        query("anger", "I see you got past my crawlers.", "Can you survive my floating heads though?")
        obs.spawnables.append("zombie_head")
        obs.obstacles["zombie_crawler"]["cooldown"] = 2500
    elif stage_number == 1:
        query("terror", "Huh?", "How did you best them?!")
        query("anger", "My zombie heads were among my best!", "If you were just stupid enough to jump into them, then you", "would be vanquished-")
        query("sadness", "Oh well, not all things go according to plan...")
        query("idle", "Now its time for my next trick.", "I haven't used these guys in a while!")
        for key in obs.obstacles:
            obs.obstacles[key]["cooldown"] = 1800

        obs.spawnables.append("zombie_crawler")
        obs.spawnables.append("zombie_charger")
    elif stage_number == 2:
        query("terror", "WHAT?!", "This is impossible!")
        query("idle", "You're much more persistant than I thought", "Let your pride be your downfall.")
        query("confusion", "I think I read somewhere about this...", "Something about... dashing?")
        query("idle", "If only I could teach my horde the forbidden knowledge-", "that they can press " + str(pygame.key.name(state.keys["dash_right"])) + " and " + str(pygame.key.name(state.keys["dash_left"])) + " to dash around...")
        query("sadness", "They're too stupid to understand that though...")
        query("anger", "ATTACK MY IMPS!")

        for key in obs.obstacles:
            obs.obstacles[key]["cooldown"] = 1400

        obs.spawnables.append("zombie_crawler")
        obs.spawnables.append("zombie_crawler")
        obs.spawnables.append("zombie_head")
        obs.spawnables.append("zombie_head")
        obs.spawnables.append("zombie_charger")

        obs.spawnables.append("zombie_imp")
    elif stage_number == 3:
        query("anger", "ARGH!")
        query("sadness", "I'm not sure what else I can pull out of my hat...")
        query("confusion", "Wait... I have an idea...", "Could it possibly work?")
        query("happiness", "IT'S INGENOUS! NEVER THOUGHT BEFORE")
        if state.balloon_destruction == "click":
            query("idle", "Nothing can stop these guys! Even CLICKING ON THEM!", "I've never personally tried that before though...")
        else:
            query("idle", "Nothing can stop these guys! Even PRESSING " + pygame.key.name(state.keys["pop_balloon"]).upper() + "!", "I've never personally tried that before though...")
        obs.spawnables.append("zombie_bomber")
    elif stage_number == 4:
        query("sadness", "That didn't work... ?")
        query("confusion", "It's a bit embarassing...", "But I'm kind of running out of enemies to throw at you")
        query("idle", "Would you be a dear and be defeated already?")
        obs.spawnables.append("zombie_miner")
    elif stage_number == 5:
        query("anger", "Well... this is it then", "You surpassed all my expections, plant.")
        query("idle", "If you expected a pot of gold for your hard work,", "then you'd be very mistaken", "I still have one final challenge!")
        query("happiness", "YOU'RE DONE FOR NOW", "As a record of your achievement, your score is", "now elligable to be ranked in the highscores!")
        query("anger", "Don't be so excited, as I have one more enemy to send!")
        query("idle", "This one is a bit ghostly...", "He might not directly hurt you, but he can sure blind you!")
        obs.spawnables.append("zombie_charger")
        obs.spawnables.append("zombie_imp")
        obs.spawnables.append("zombie_miner")
        obs.spawnables.append("zombie_shield")
        for key in obs.obstacles:
            obs.obstacles[key]["cooldown"] = 1200
    elif stage_number == 6:
        query("sadness", "I've truly exhausted everything...")
        query("idle", "You win, " + state.current_skin + "... You've finally-", "unlocked freeplay- there is no end!")
        query("anger", "It will get a lot harder from now on.")
        query("happiness", "GOOD BYE AND FARE WELL " + state.current_skin.upper() + "!!")
        for key in obs.obstacles:
            obs.obstacles[key]["cooldown"] = 900