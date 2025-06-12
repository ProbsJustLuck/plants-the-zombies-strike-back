# Contains many, many lines of code related to rendering certain aspects of the game, like menus or obstacles or animations.
# this code might just be spaghetti, but it works and it isn't laggy.

import pygame
import assets
import state
import obstacles.main as obs
import constants
from random import randint


def display_score(screen: pygame.Surface, start_time: int) -> int:
    """
    Calculates and displays the current score to the user.

    This function uses the current pause time and current dialogue time and subtracts from the current time in ticks, then renders it at the start of the screen.

    Args:
        screen (pygame.Surface): The surface (usually the screen) of which the score will be drawn on
        start
        start_time (int): The starting time (in milliseconds), used to zero the score at a specific starting time

    Returns:
        int: The adjusted game score (in milliseconds)
    """
    time = pygame.time.get_ticks() - start_time - state.pause_time - state.dialogue_time - max((state.pause_time_add - state.pause_time_old), (state.dialogue_time_add - state.dialogue_time_old)) + (state.boosting_score_total + (state.boosting_score_add - state.boosting_score_old))

    score_surf = pygame.transform.scale_by(assets.game_font.render(str(time // 100), False, "Black"), 3)
    score_rect = score_surf.get_rect(center=(400, 50))

    screen.blit(score_surf, score_rect)
    return time


def display_start_screen() -> None:
    """
    Renders the starting menu on screen.

    Draws the title text and game message onto a background with an enemy in the center.

    Args:
        None

    Returns:
        None
    """

    assets.screen.blit(assets.start_screen, assets.start_screen.get_rect(topleft = (0, 0)))
    assets.screen.blit(assets.zombie_stare, assets.zombie_stare.get_rect(center = (400, 250)))


    if assets.start_opacity < 255: assets.start_opacity += 3

    text = add_outline_to_image(create_text("PLANTS", "#1c6e18", 80), thickness=3, outline_color=(0, 0, 0))
    text.set_alpha(assets.start_opacity)
    assets.screen.blit(text, text.get_rect(center = (400, 80)))

    text = add_outline_to_image(create_text("the zombies strike back", "#1c6e18", 40), thickness=2, outline_color=(0, 0, 0))
    text.set_alpha(assets.start_opacity)
    assets.screen.blit(text, text.get_rect(center = (400, 120)))

    # START GAME
    state.start_game_rect = create_button(400, 200, "START GAME", assets.start_opacity)

    # INFOPEDIA
    state.infopedia_rect = create_button(475, 250, "INFOPEDIA", assets.start_opacity)

    # CONTROLS
    state.controls_rect = create_button(325, 250, "OPTIONS", assets.start_opacity)

    # QUIT
    state.quit_rect = create_button(400, 300, "QUIT GAME", assets.start_opacity)

    draw_text(400, 350, "Press " + str(pygame.key.name(state.keys["jump"])) + " to start!", "#3cd334", 30)


def display_controls_screen() -> None:
    """
    Renders the options menu on screen.

    Args:
        None

    Returns:
        None
    """

    assets.screen.blit(assets.start_screen, assets.start_screen.get_rect(topleft = (0, 0)))
    assets.screen.blit(assets.zombie_stare, assets.zombie_stare.get_rect(center = (400, 250)))

    text = add_outline_to_image(create_text("Options", "#1c6e18", 60), thickness=3, outline_color=(0, 0, 0))
    assets.screen.blit(text, text.get_rect(center = (400, 80)))
    controls_bounds = pygame.Surface((250, 110))
    controls_bounds.fill("#717171")
    assets.screen.blit(add_outline_to_image(controls_bounds, 3, (0, 0, 0)), (275, 140))

    # Depending on the options section, show different config options
    if state.controls_sect == "Controls":
        # Each individual key needs to change text if we're waiting on key or not. It also needs to render tooltips but we can't run the conventional create_button as that has a background
        # We also adjust the width of each key to match the size of the control. Space is wider than "x" for example. This ensures accurate tooltips
        if state.waiting_for_key[1] != "jump": text = create_text("Jump: " + str(pygame.key.name(state.keys["jump"]).title()), "Black", 30)
        else: text = create_text("Jump: Waiting...", "Black", 30)
        text_rect = text.get_rect(topleft = assets.jump_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.jump_rect.width = text_rect.width
        info = render_tooltip(assets.jump_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        if state.waiting_for_key[1] != "dash_right": text = create_text("Dash Right: " + str(pygame.key.name(state.keys["dash_right"]).title()), "Black", 30)
        else: text = create_text("Dash Right: Waiting...", "Black", 30)
        text_rect = text.get_rect(topleft = assets.dash_right_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.dash_right_rect.width = text_rect.width
        info = render_tooltip(assets.dash_right_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        if state.waiting_for_key[1] != "dash_left": text = create_text("Dash Left: " + str(pygame.key.name(state.keys["dash_left"]).title()), "Black", 30)
        else: text = create_text("Dash Left: Waiting...", "Black", 30)
        text_rect = text.get_rect(topleft = assets.dash_left_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.dash_left_rect.width = text_rect.width
        info = render_tooltip(assets.dash_left_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        if state.waiting_for_key[1] != "pop_balloon": text = create_text("Pop Balloon: " + str(pygame.key.name(state.keys["pop_balloon"]).title()), "Black", 30)
        else: text = create_text("Pop Balloon: Waiting...", "Black", 30)
        text_rect = text.get_rect(topleft = assets.pop_balloon_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.pop_balloon_rect.width = text_rect.width
        info = render_tooltip(assets.pop_balloon_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])
    elif state.controls_sect == "Difficulty":
        # Render each individual option. Each copies almost exactly as keybinds, but it doesn't need the specific logic, just a toggle for each option
        text = create_text("Dashing: " + str(state.dash_freedom.title()), "Black", 25)
        text_rect = text.get_rect(topleft = assets.dash_freedom_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.dash_freedom_rect.width = text_rect.width
        info = render_tooltip(assets.dash_freedom_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        text = create_text("Score Thresholds: " + str(state.score_thresholds.title()), "Black", 25)
        text_rect = text.get_rect(topleft = assets.score_thresholds_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.score_thresholds_rect.width = text_rect.width
        info = render_tooltip(assets.score_thresholds_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        text = create_text("Starting Lives: " + str(state.starting_lives), "Black", 25)
        text_rect = text.get_rect(topleft = assets.lives_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.lives_rect.width = text_rect.width
        info = render_tooltip(assets.lives_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        text = create_text("Balloon Destruction: " + str(state.balloon_destruction.title()), "Black", 25)
        text_rect = text.get_rect(topleft = assets.balloon_destruction_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.balloon_destruction_rect.width = text_rect.width
        info = render_tooltip(assets.balloon_destruction_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        text = create_text("Sound FX: " + str(state.sound_fx).upper(), "Black", 25)
        text_rect = text.get_rect(topleft = assets.sound_fx_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.sound_fx_rect.width = text_rect.width
        info = render_tooltip(assets.sound_fx_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])

        text = create_text("Music: " + str(state.music).upper(), "Black", 25)
        text_rect = text.get_rect(topleft = assets.music_rect.topleft)
        assets.screen.blit(text, text_rect)
        assets.music_rect.width = text_rect.width
        info = render_tooltip(assets.music_rect)
        if info[0] != None: assets.screen.blit(info[0], info[1])
    elif state.controls_sect == "Skins":
        # The most annoying part, handwriting each lore of each plant and making sure it's all centered and aligned.
        if state.current_skin == "sunflower":
            scaled = pygame.transform.scale_by(assets.sunflower_player_stare, 1.9)
            assets.screen.blit(scaled, scaled.get_rect(center = (313, 197)))

            HEIGHT = 168
            ADD = 11
            text = create_text("This sunflower once lost", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 1)))
            text = create_text("all of its petals when", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 2)))
            text = create_text("the zombies attacked.", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 3)))
            text = create_text("There's nothing more it wants", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 4)))
            text = create_text("but to see the eradication", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 5)))
            text = create_text("of all zombies.", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 6)))
        elif state.current_skin == "carrot":
            scaled = pygame.transform.scale_by(assets.carrot_player_stare, 1.9)
            assets.screen.blit(scaled, scaled.get_rect(center = (313, 197)))

            HEIGHT = 168
            ADD = 11
            text = create_text("There's something oddly", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 1)))
            text = create_text("suspicious with this carrot.", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 2)))
            text = create_text("No one can ever tell, but its", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 3)))
            text = create_text("up to something. Mark my", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 4)))
            text = create_text("words...", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 5)))
        elif state.current_skin == "banana":
            scaled = pygame.transform.scale_by(assets.banana_player_stare, 1.9)
            assets.screen.blit(scaled, scaled.get_rect(center = (313, 197)))

            HEIGHT = 168
            ADD = 11
            text = create_text("He is a bit lacking in terms", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 1)))
            text = create_text("terms of intelligence. Did that", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 2)))
            text = create_text("stop him from persuing his", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 3)))
            text = create_text("dreams of being a walking plant", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 4)))
            text = create_text("even as a banana tree?", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 5)))
            text = create_text("It somehow seemed to work", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 6)))
            text = create_text("out well...", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (353, HEIGHT + ADD * 7)))
        elif state.current_skin == "strawberry":
            scaled = pygame.transform.scale_by(assets.strawberry_player_stare, 1.9)
            assets.screen.blit(scaled, scaled.get_rect(center = (313, 197)))

            HEIGHT = 168
            ADD = 11
            text = create_text("She's always been interested", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 1)))
            text = create_text("in flowers, ever since she", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 2)))
            text = create_text("was a child. One day, with", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 3)))
            text = create_text("the help of evil witches, she", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 4)))
            text = create_text("will transform into one. Is it", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 5)))
            text = create_text("too fictional? We'll never know.", "black", 20)
            assets.screen.blit(text, text.get_rect(midleft = (356, HEIGHT + ADD * 6)))

        # Depending on if the button is selected or not, we need to render the outline a different way. It doesn't need tooltips
        sunflower_button = pygame.Surface((8, 8))
        sunflower_button.fill((151, 93, 47))
        if state.current_skin == "sunflower":
            sunflower_button = add_outline_to_image(sunflower_button, 3, (0, 0, 0))
        else:
            sunflower_button = add_outline_to_image(sunflower_button, 2, (86, 86, 86))
        state.sunflower_rect = sunflower_button.get_rect(center = (375, 155))
        assets.screen.blit(sunflower_button, state.sunflower_rect)

        carrot_button = pygame.Surface((8, 8))
        carrot_button.fill((237, 146, 0))
        if state.current_skin == "carrot":
            carrot_button = add_outline_to_image(carrot_button, 3, (0, 0, 0))
        else:
            carrot_button = add_outline_to_image(carrot_button, 2, (86, 86, 86))
        state.carrot_rect = carrot_button.get_rect(center = (400, 155))
        assets.screen.blit(carrot_button, state.carrot_rect)

        banana_button = pygame.Surface((8, 8))
        banana_button.fill((255, 206, 47))
        if state.current_skin == "banana":
            banana_button = add_outline_to_image(banana_button, 3, (0, 0, 0))
        else:
            banana_button = add_outline_to_image(banana_button, 2, (86, 86, 86))
        state.banana_rect = banana_button.get_rect(center = (425, 155))
        assets.screen.blit(banana_button, state.banana_rect)

        strawberry_button = pygame.Surface((8, 8))
        strawberry_button.fill((243, 32, 20))
        if state.current_skin == "strawberry":
            strawberry_button = add_outline_to_image(strawberry_button, 3, (0, 0, 0))
        else:
            strawberry_button = add_outline_to_image(strawberry_button, 2, (86, 86, 86))
        state.strawberry_rect = strawberry_button.get_rect(center = (450, 155))
        assets.screen.blit(strawberry_button, state.strawberry_rect)

    # back button
    state.controls_back_rect = create_button(255, 153, "<<", -1, 30, 5, 2)

    # controls section
    state.options_controls_rect = create_button(222, 180, "CONTROLS", -1, 30, 5, 2, True)

    # difficulty section
    state.options_difficulty_rect = create_button(214, 210, "DIFFICULTY", -1, 30, 5, 2, True)

    # skins section
    state.options_skins_rect = create_button(240, 240, "SKINS", -1, 30, 5, 2, True)


def display_infopedia() -> None:
    """
    Renders the infopedia menu on screen.

    Args:
        None

    Returns:
        None
    """
    assets.screen.blit(assets.start_screen, assets.start_screen.get_rect(topleft = (0, 0)))
    assets.screen.blit(assets.zombie_stare, assets.zombie_stare.get_rect(center = (400, 250)))

    text = add_outline_to_image(create_text("Infopedia", "#1c6e18", 60), thickness=3, outline_color=(0, 0, 0))
    assets.screen.blit(text, text.get_rect(center = (400, 80)))
    controls_bounds = pygame.Surface((370, 140))
    controls_bounds.fill("#717171")
    assets.screen.blit(add_outline_to_image(controls_bounds, 3, (0, 0, 0)), (250, 140))

    # Easier for fine adjustments to just set a specific starting Y and space between each button
    X_POS = 590
    TEXT_SIZE = 21
    WIDTH = 67
    state.crawler_rect = create_button(X_POS, 153, "Crawler", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.head_rect = create_button(X_POS, 173, "Head", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.charger_rect = create_button(X_POS, 193, "Charger", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.bomber_rect = create_button(X_POS, 213, "Bomber", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.imp_rect = create_button(X_POS, 233, "Imp", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.miner_rect = create_button(X_POS, 253, "Miner", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)
    state.shield_rect = create_button(X_POS, 273, "Shield", -1, TEXT_SIZE, 2, 1, True, width=WIDTH)

    # Probably the longest part- individually writing lore and making sure the size and all is good
    match state.viewing_enemy:
        case "crawler":
            zombie = pygame.transform.scale_by(assets.zombie_crawler_walk[0], 1.5)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE CRAWLER", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 5", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (350, 190)))
            text = create_text("Threat Level: Low", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  This zombie loves to nibble at the toes of", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("unsuspecting victims. They say that those who", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("are affected seem to have their memory of such", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("incidents wiped. Very odd.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("A simple jump will defeat any hazard it brings.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
        case "head":
            zombie = pygame.transform.scale_by(assets.zombie_head_walk[0], 1.5)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE HEAD", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 5", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (350, 190)))
            text = create_text("Threat Level: Low", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  Zombies vs plants? What is that?", "black", 14, False, True)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("It has red eyes. Look at it.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("What is it? Why does it fly? Where is it going?", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("Nobody has the answers. Just don't jump into it,", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("and it poses no threat. ", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
            text = create_text("You do have a brain, right?", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 6)))
        case "charger":
            zombie = pygame.transform.scale_by(assets.zombie_charger_walk[0], 1)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE CHARGER", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 0-20 !!", "black", 15)
            rect = text.get_rect(bottomleft = (350, 190))
            assets.screen.blit(text, rect)
            text = create_text("Threat Level: Medium", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))
            if rect.collidepoint(pygame.mouse.get_pos()):
                tooltip = add_outline_to_image(add_background_to_text(create_text("This zombie speeds up after spawning.", "black", 15), "#C5C5C5", 13), 1, (0, 0, 0))
                text = create_text(">>", "#000000", 17)
                tooltip.blit(text, (5, 2))
                tooltip_rect = tooltip.get_rect(bottomleft = pygame.mouse.get_pos())
                assets.screen.blit(tooltip, tooltip_rect)

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  He was just some guy working in demolition", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("when the outbreak hit. Now all he ever does is", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("charge at anything. Pure muscle, not any brain.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("The movement is pretty unpredictable. You might", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("want to dash up and past the charger as it", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
            text = create_text("runs past you.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 6)))
        case "bomber":
            zombie = pygame.transform.scale_by(assets.zombie_bomber_walk[1], 1)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE BOMBER", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 0.333", "black", 15)
            rect = text.get_rect(bottomleft = (350, 190))
            assets.screen.blit(text, rect)
            text = create_text("Threat Level: Low", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  Has a love for homemade bombs and a", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("rather self-inflicted fear of airport TSA.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("Less of an enemy and more like a bootleg", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("powerup. Try to pop the bomber when a bunch of", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("obstacles are near it to clear the field for a", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
            text = create_text("second or two. Don't let it get too close!", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 6)))
        case "imp":
            zombie = pygame.transform.scale_by(assets.zombie_imp_walk[0], 1)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE IMP", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 5 !!", "black", 15)
            rect = text.get_rect(bottomleft = (350, 190))
            assets.screen.blit(text, rect)
            text = create_text("Threat Level: High", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))
            if rect.collidepoint(pygame.mouse.get_pos()):
                tooltip = add_outline_to_image(add_background_to_text(create_text("This zombie only moves in the air.", "black", 15), "#C5C5C5", 13), 1, (0, 0, 0))
                text = create_text(">>", "#000000", 17)
                tooltip.blit(text, (5, 2))
                tooltip_rect = tooltip.get_rect(bottomleft = pygame.mouse.get_pos())
                assets.screen.blit(tooltip, tooltip_rect)

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  It's very scary.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("Try not to move when the imp lands next to you.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("It physically can't kill you if it isn't moving", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("unless you move into it. Try to dash under the imp", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("as it jumps too. It's much easier to dodge at the", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
            text = create_text("peak of the jump. Good luck!", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 6)))
        case "miner":
            zombie = pygame.transform.scale_by(assets.zombie_miner_walk[2], 1.2)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE MINER", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 3/5 !!", "black", 15)
            rect = text.get_rect(bottomleft = (350, 190))
            assets.screen.blit(text, rect)
            text = create_text("Threat Level: Medium", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))
            if rect.collidepoint(pygame.mouse.get_pos()):
                tooltip = add_outline_to_image(add_background_to_text(create_text("This zombie moves faster when it is unburrowed.", "black", 15), "#C5C5C5", 13), 1, (0, 0, 0))
                text = create_text(">>", "#000000", 17)
                tooltip.blit(text, (5, 2))
                tooltip_rect = tooltip.get_rect(bottomleft = pygame.mouse.get_pos())
                assets.screen.blit(tooltip, tooltip_rect)

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  Fell in love with prospecting. As a child,", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("it yearned for the mines.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("It cannot kill you when it is burrowing. When it", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("is unburrowing, try to either stay at the far", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("left of the burrow, or anywhere past the burrow", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
        case "shield":
            zombie = pygame.transform.scale_by(assets.zombie_shield_walk[0], 1.2)
            assets.screen.blit(zombie, zombie.get_rect(center = (305, 210)))

            text = add_outline_to_image(create_text("ZOMBIE SHIELD", "red", 30), 1, (0, 0, 0))
            assets.screen.blit(text, text.get_rect(center = (450, 160)))
            text = create_text("Mov. Speed: 1", "black", 15)
            rect = text.get_rect(bottomleft = (350, 190))
            assets.screen.blit(text, rect)
            text = create_text("Threat Level: High", "black", 15)
            assets.screen.blit(text, text.get_rect(bottomleft = (450, 190)))

            START = 200
            X_START = 352
            DIFF = 12
            text = create_text("  Awfully spooky and ghostly.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 1)))
            text = create_text("Although it cannot directly hurt you, this", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 2)))
            text = create_text("creature can cause major psycological damage,", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 3)))
            text = create_text("as it can block vision onto other enemies.", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 4)))
            text = create_text("You should run through it and keep heavy track", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 5)))
            text = create_text("of obstacles. Don't get overwhelmed!", "black", 13)
            assets.screen.blit(text, text.get_rect(bottomleft = (X_START, START + DIFF * 6)))

    # back button
    state.controls_back_rect = create_button(230, 153, "<<", -1, 30, 5, 2)


def display_end_screen() -> None:
    """
    Renders the ending menu on screen.

    Draws a player and some text on a black background

    Args:
        None

    Returns
        None
    """

    assets.screen.fill("black")
    assets.screen.blit(assets.player_stare, assets.player_stare.get_rect(center = (400, 200)))

    assets.score_text = pygame.transform.scale_by(assets.game_font.render(f"Score: {state.score // 100}", False, "Green"), 2)
    assets.screen.blit(assets.game_over, assets.game_over.get_rect(center = (400, 80)))
    assets.screen.blit(assets.score_text, assets.score_text.get_rect(center = (400, 300)))

    text = create_text("Press " + pygame.key.name(state.keys["jump"]) + " to restart", "Green", 40)
    assets.screen.blit(text, text.get_rect(center = (400, 330)))

    # High scores
    # If we're above a specific score (depending on difficulty, we'll rewrite the high-score file.)
    if (state.score // 100 >= 1500 and state.score_thresholds == "normal") or (state.score // 100 >= 360 and state.score_thresholds == "easy"):
        scores = []
        with open("high_scores.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line: continue # get rid of whitespaces- strip would leave an empty line, and empty strings are "false"
                skin, score_str = line.split(":")
                scores.append([skin, int(score_str)]) # Separate the skin and the score into two items in a sublist, then append that into a bigger main scores list

        player = [state.current_skin.title(), state.score // 100]
        scores.append(player) # Append the current player skin and score to a sublist, and append it to the main scores list

        scores.sort(key=lambda item: item[1], reverse=True) # Learned that lambda is an anonymous function in python- grab the scores only from each individual sublist and sort based off those
        top_five = scores[:5] # Take the first five scores only (disgarding the 6th)

        with open("high_scores.txt", "w") as f:
            for skin, score in top_five:
                f.write(f"{skin}:{score}\n") # Rewrite each score onto the file

    scores = []
    with open("high_scores.txt", "r") as f:
        for line in f:
            # The exactly same method we did above, this time we just read the values (incase we didn't make it to a score threshold)
            line = line.strip()
            if not line: continue # get rid of whitespaces (same as above)
            skin, score_str = line.split(":")
            scores.append([skin, int(score_str)])
    
    score_bound = pygame.Surface((200, 170))
    score_bound.fill("#717171")
    assets.screen.blit(score_bound, score_bound.get_rect(center = (170, 200)))

    text = create_text("High Scores", "black", 35, True)
    assets.screen.blit(text, text.get_rect(center = (170, 145)))

    item = scores[0]
    text = create_text(f"{item[0]}: {item[1]}", "black", 25)
    assets.screen.blit(text, text.get_rect(center = (170, 175)))

    item = scores[1]
    text = create_text(f"{item[0]}: {item[1]}", "black", 25)
    assets.screen.blit(text, text.get_rect(center = (170, 195)))

    item = scores[2]
    text = create_text(f"{item[0]}: {item[1]}", "black", 25)
    assets.screen.blit(text, text.get_rect(center = (170, 215)))

    item = scores[3]
    text = create_text(f"{item[0]}: {item[1]}", "black", 25)
    assets.screen.blit(text, text.get_rect(center = (170, 235)))

    item = scores[4]
    text = create_text(f"{item[0]}: {item[1]}", "black", 25)
    assets.screen.blit(text, text.get_rect(center = (170, 255)))
    #region Last killed by

    # Main bg
    surf = pygame.Surface((160, 200), pygame.SRCALPHA) # for some reason surfaces need this tag to be rotated
    surf.fill("#E6E6E6")
    surf = pygame.transform.rotate(surf, -6)
    assets.screen.blit(surf, surf.get_rect(center = (650, 200)))

    # sub bg
    surf = pygame.Surface((140, 140), pygame.SRCALPHA)
    surf.fill("#AEAEAE")
    surf = pygame.transform.rotate(surf, -6)
    assets.screen.blit(surf, surf.get_rect(center = (650, 180)))

    text = create_text("Killed by", "black", 18)
    text = pygame.transform.rotate(text, -6)
    assets.screen.blit(text, text.get_rect(center = (650, 265)))

    match state.last_killed_by:
        case "zombie_crawler":
            zombie = pygame.transform.scale_by(assets.zombie_crawler_walk[0], 1.5)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE CRAWLER", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
        case "zombie_head":
            zombie = pygame.transform.scale_by(assets.zombie_head_walk[0], 1.5)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE HEAD", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
        case "zombie_charger":
            zombie = pygame.transform.scale_by(assets.zombie_charger_walk[0], 1)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE CHARGER", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
        case "zombie_bomber":
            zombie = pygame.transform.scale_by(assets.zombie_bomber_walk[0], 1.5)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE BOMBER", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
        case "zombie_imp":
            zombie = pygame.transform.scale_by(assets.zombie_imp_walk[0], 1.5)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE IMP", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
        case "zombie_miner":
            zombie = pygame.transform.scale_by(assets.zombie_miner_walk[2], 1.5)
            zombie = pygame.transform.rotate(zombie, -6)
            assets.screen.blit(zombie, zombie.get_rect(center = (650, 180)))

            text = create_text("ZOMBIE MINER", "black", 24)
            text = pygame.transform.rotate(text, -6)
            assets.screen.blit(text, text.get_rect(center = (650, 278)))
    #endregion


def player_animation() -> None:
    """
    Renders the player on screen.

    Changes the player sprite depending on the player's current state and animation progress, then renders it on screen.

    Args:
        None
    
    Returns:
        None
    """

    if state.dashing[0] and state.dashing[2] == "right":
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_dash_right
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_dash_right
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_dash_right
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_dash_right
    elif state.dashing[0] and state.dashing[2] == "left":
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_dash_left
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_dash_left
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_dash_left
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_dash_left
    elif assets.player_rect.bottom < 300:
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_jump # If we're above ground, jump
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_jump
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_jump
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_jump
    else:
        assets.player_index += 0.1
        if assets.player_index >= len(assets.sunflower_player_walk): assets.player_index = 0
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_walk[int(assets.player_index)]
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_walk[int(assets.player_index)]
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_walk[int(assets.player_index)]
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_walk[int(assets.player_index)]
    assets.player_hitbox.center = assets.player_rect.center

    if (state.invulnerable and (pygame.time.get_ticks() - state.invulnerability_frames) % 400 < 200) or (state.tmp_invul and (pygame.time.get_ticks() - state.tmp_invul_frames) % 400 < 200): # If we're invulnerable and the frame is 0-200/400, then we should be invisible (to mimic flashing)
        assets.player_surf.set_alpha(0)
    else:
        assets.player_surf.set_alpha(255)
    assets.screen.blit(assets.player_surf, assets.player_rect)


def render_player() -> None:
    """
    Renders the player on screen.

    Changes the player sprite depending on the player's current state, then renders it on screen.

    Args:
        None
    
    Returns:
        None
    """
    # Used for when we pause and don't want to animate the player)
    if state.dashing[0] and state.dashing[2] == "right":
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_dash_right
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_dash_right
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_dash_right
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_dash_right
    elif state.dashing[0] and state.dashing[2] == "left":
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_dash_left
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_dash_left
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_dash_left
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_dash_left
    elif assets.player_rect.bottom < 300:
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_jump # If we're above ground, jump
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_jump
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_jump
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_jump
    else:
        if state.current_skin == "sunflower": assets.player_surf = assets.sunflower_player_walk[int(assets.player_index)]
        elif state.current_skin == "carrot": assets.player_surf = assets.carrot_player_walk[int(assets.player_index)]
        elif state.current_skin == "banana": assets.player_surf = assets.banana_player_walk[int(assets.player_index)]
        elif state.current_skin == "strawberry": assets.player_surf = assets.strawberry_player_walk[int(assets.player_index)]
    assets.screen.blit(assets.player_surf, assets.player_rect)


def render_background() -> None:
    """
    Renders the background on screen.

    Moves the image forward by 1 pixel every frame, then renders it on screen.

    Args:  
        None

    Returns:
        None
    """
    # Move it along and teleport it back to the start if it reaches the left
    if not state.paused:
        assets.sky_pos_1 -= 1
        assets.sky_pos_2 -= 1
        if assets.sky_pos_2 <= 0:
            assets.sky_pos_1 = 0
            assets.sky_pos_2 = 800
    assets.screen.blit(assets.SKY_SURF, (assets.sky_pos_1, 0))
    assets.screen.blit(assets.SKY_SURF, (assets.sky_pos_2, 0))


def handle_animations() -> None:
    """
    Handles and ticks timers relating to animation.

    Args:
        None

    Returns:
        None
    """
    # Most just change a sprite to another at a specific interval then reset the animation timer
    current_tick = pygame.time.get_ticks()
    if current_tick > assets.timers["zombie_head"]:
        if obs.obstacles["zombie_head"]["index"] == 0: obs.obstacles["zombie_head"]["index"] = 1
        else: obs.obstacles["zombie_head"]["index"] = 0
        obs.obstacles["zombie_head"]["surf"] = assets.zombie_head_walk[obs.obstacles["zombie_head"]["index"]]
        assets.timers["zombie_head"] += obs.obstacles["zombie_head"]["animation_cooldown"]
    if current_tick > assets.timers["zombie_crawler"]:
        if obs.obstacles["zombie_crawler"]["index"] == 0: obs.obstacles["zombie_crawler"]["index"] = 1
        else: obs.obstacles["zombie_crawler"]["index"] = 0
        obs.obstacles["zombie_crawler"]["surf"] = assets.zombie_crawler_walk[obs.obstacles["zombie_crawler"]["index"]]
        assets.timers["zombie_crawler"] += obs.obstacles["zombie_crawler"]["animation_cooldown"]
    if current_tick > assets.timers["zombie_charger"]:
        if obs.obstacles["zombie_charger"]["index"] == 1: 
            obs.obstacles["zombie_charger"]["index"] = 2
            for i in range(len(state.obstacle_rect_list)):
                if state.obstacle_rect_list[i][1] == "zombie_charger": 
                    state.obstacle_rect_list[i][0].y = constants.GROUND_Y - 70
                    obs.obstacles["zombie_charger"]["surf"] = assets.zombie_charger_walk[obs.obstacles["zombie_charger"]["index"]]
                    assets.screen.blit(obs.obstacles["zombie_charger"]["surf"], state.obstacle_rect_list[i][0])
        elif obs.obstacles["zombie_charger"]["index"] == 2: obs.obstacles["zombie_charger"]["index"] = 1
        obs.obstacles["zombie_charger"]["surf"] = assets.zombie_charger_walk[obs.obstacles["zombie_charger"]["index"]]
        assets.timers["zombie_charger"] += obs.obstacles["zombie_charger"]["animation_cooldown"]
    if current_tick > assets.timers["zombie_bomber"]:
        if obs.obstacles["zombie_bomber"]["index"] == 0: obs.obstacles["zombie_bomber"]["index"] = 1
        elif obs.obstacles["zombie_bomber"]["index"] == 1: obs.obstacles["zombie_bomber"]["index"] = 0

        elif obs.obstacles["zombie_bomber"]["index"] == 2: obs.obstacles["zombie_bomber"]["index"] = 3
        elif obs.obstacles["zombie_bomber"]["index"] == 3: obs.obstacles["zombie_bomber"]["index"] = 2

        elif obs.obstacles["zombie_bomber"]["index"] == 4: obs.obstacles["zombie_bomber"]["index"] = 5
        elif obs.obstacles["zombie_bomber"]["index"] == 5: obs.obstacles["zombie_bomber"]["index"] = 4

        obs.obstacles["zombie_bomber"]["surf"] = assets.zombie_bomber_walk[obs.obstacles["zombie_bomber"]["index"]]
        assets.timers["zombie_bomber"] += obs.obstacles["zombie_bomber"]["animation_cooldown"]
    if current_tick > assets.timers["explosion"]:
        assets.timers["explosion"] += constants.EXPLOSION_TICKS_PER_FRAME

        if assets.explosion_frame != -1:
            assets.explosion_frame += 1
            if assets.explosion_frame == len(assets.explosion): assets.explosion_frame = -1
    if assets.explosion_frame != -1:
        rect = assets.explosion[assets.explosion_frame].get_rect(center = (assets.explosion_pos))
        if rect.colliderect(assets.player_hitbox):
            state.last_killed_by = "zombie_bomber"
            obs.kill_player()

        assets.screen.blit(assets.explosion[assets.explosion_frame], rect)
    if current_tick > assets.timers["zombie_imp"]:
        assets.timers["zombie_imp"] += obs.obstacles["zombie_imp"]["animation_cooldown"]
        obs.obstacles["zombie_imp"]["speed"] = -24
    obs.obstacles["zombie_imp"]["speed"] += 1
    if current_tick > assets.timers["zombie_miner"]:
        assets.timers["zombie_miner"] += obs.obstacles["zombie_miner"]["animation_cooldown"]
        if obs.obstacles["zombie_miner"]["index"] == 2: obs.obstacles["zombie_miner"]["index"] = 3
        else: obs.obstacles["zombie_miner"]["index"] = 2
        obs.obstacles["zombie_miner"]["surf"] = assets.zombie_miner_walk[obs.obstacles["zombie_miner"]["index"]]
    if current_tick > assets.timers["zombie_shield"]:
        assets.timers["zombie_shield"] += obs.obstacles["zombie_shield"]["animation_cooldown"]
        obs.obstacles["zombie_shield"]["index"] += 1
        if obs.obstacles["zombie_shield"]["index"] == 8: obs.obstacles["zombie_shield"]["index"] = 0
        obs.obstacles["zombie_shield"]["surf"] = assets.zombie_shield_walk[obs.obstacles["zombie_shield"]["index"]]
    if (current_tick - state.invulnerability_frames) > 130 and state.hurt_fx == True:
        state.hurt_fx = False
    if (current_tick - state.invulnerability_frames) > 2000 and state.invulnerable:
        state.invulnerable = False
    if (current_tick - assets.last_powerup_spawn) > assets.powerup_cooldown and ((state.score_thresholds == "normal" and state.score // 100 > 900) or (state.score_thresholds == "easy" and state.score // 100 > 240)):
        assets.powerup_cooldown = randint(25000, 30000)
        assets.last_powerup_spawn = pygame.time.get_ticks()
        rand = randint(0, 2)
        if rand == 0:
            assets.active = "score_booster"
        elif rand == 1:
            assets.active = "invulnerability"
        else:
            assets.active = "lives"
        assets.powerup_rect.left = 900
    if (current_tick - state.boosting_score_frames) > 10000 and state.boosting_score == True: state.boosting_score = False
    if (current_tick - state.tmp_invul_frames) > 5000 and state.tmp_invul == True: state.tmp_invul = False


def draw_text(x: int, y: int, string: str, color: str, size: int = 20, bold: bool=False, italic: bool=False) -> None:
    """
    Draws text at a specific location on screen.

    Automatically generates the font and text properties then renders on screen.

    Args:
        x (int): Represents the x coordinate of the center of the text.
        y (int): Represents the y coordinate of the center of the text.
        string (str): The string to be drawn on screen.
        color (str): The color of the text.
        size (int, optional): The size of the text. Defaults to 20.
        bold (bool, optional): Whether the text is bold or not. Defaults to False.
        italic (bool, optional): Whether the text is in italics or not. Defaults to False

    Returns:
        None
    """

    font = pygame.font.Font("assets/font/Pixeltype.ttf", size)
    font.set_bold(bold)
    font.set_bold(italic)
    text = font.render(string, False, color)
    textbox = text.get_rect(center = (x, y))
    assets.screen.blit(text, textbox)


def create_text(string: str, color: str, size: int = 20, bold: bool=False, italic: bool=False) -> pygame.Surface:
    """
    Creates and returns a text object with certain attributes.

    Args:
        string (str): The text to be created
        color (str): The color of the text
        size (int, optional): The size of the text. Defaults to 20
        bold (bool, optional): Whether the text is bold or not. Defaults to False
        italic (bool, optional): Whether the text is italicized or not. Defaults to False

    Returns:
        pygame.Surface
    """

    font = pygame.font.Font("assets/font/Pixeltype.ttf", size)
    font.set_bold(bold)
    font.set_italic(italic)
    text = font.render(string, False, color)
    return text


def add_outline_to_image(image: pygame.Surface, thickness: int, outline_color: tuple | str) -> pygame.Surface:
    """
    Outlines a surface with an outline color.

    Args:
        image (pygame.Surface): The original surface to be outlined
        thickness (int): How many pixels thick the outline should be.
        color (tuple | str): The color of the outline (RGB or hex)

    Returns:
        pygame.Surface: A new surface, sized (orig_width + 2*thickness, 
                        orig_height + 2*thickness), containing the outlined image.
    """
    outlined_surf = pygame.Surface((image.get_width()  + 2 * thickness, image.get_height() + 2 * thickness), flags=pygame.SRCALPHA)  # allow per-pixel alpha, blitting without it can be silly
    
    base_copy = image.copy().convert_alpha()
    black_copy = image.copy().convert_alpha()
    black_copy.fill(outline_color + (255,), None, pygame.BLEND_RGBA_MULT)

    # Cool method to add a border around an image
    # Make 8 black copies of the image, then blit the original onto the middle.
    for dx in range(-thickness, thickness + 1): # could be laggy? its 8x around (before it was 4 but looked funny)
        for dy in range(-thickness, thickness + 1):
            if dx == 0 and dy == 0:
                continue # skip the center
            outlined_surf.blit(black_copy, (dx + thickness, dy + thickness))

    outlined_surf.blit(base_copy, (thickness, thickness))

    return outlined_surf


def add_background_to_text(text: pygame.Surface, bg_color: tuple | str, padding: int=1) -> pygame.Surface:
    """
    Adds a background color to text with a specific padding.
    
    Args:
        text (pygame.Surface): The text surface to be adjusted.
        bg_color (tuple | str): The background color to be set to
        padding (int, optional): The padding of the background text (multiplied by a factor of 2). Defaults to 1
    
    Returns:
        pygame.Surface: The updated text with a new background
    """
    bounds = text.get_bounding_rect()    
    width, height = bounds.size
    
    width += 2 * padding
    height += 2 * padding
    surf = pygame.Surface((width, height))

    surf.fill(bg_color)
    surf.blit(text, (padding, padding), area=bounds) # Only grab pixels from the bounds
    return surf


def add_bg_to_text_width(text: pygame.Surface, bg_color: tuple | str, width: int, padding: int=1) -> pygame.Surface:   
    """
    Adds a background to text with a specific background width.

    Args:
        text (pygame.Surface): The text to add a background to
        bg_color (tuple | str): The background color of the text
        width (int): The width of the background
        padding (int, optional): The padding of the background. Defaults to 1
    """
    txt_width, height = text.size
    
    height += 2 * padding

    surf = pygame.Surface((width, height))

    surf.fill(bg_color)
    surf.blit(text, ((width - txt_width) // 2, padding)) 
    return surf


def render_tooltip(rect: pygame.Rect) -> None:
    """
    A helper function to display tooltips when hovering over rects.

    Kinda "hardcodes" the tooltips but it works fine

    Args:
        rect (pygame.Rect): The rectangle to check for collisions to display the toolip

    Returns:
        None
    """
    msg = ""

    if not rect.collidepoint(pygame.mouse.get_pos()): return [None, None]

    match rect:
        case state.start_game_rect: msg = "Click to start a new game!"
        case state.controls_rect: msg = "Click to view and customize game options!"
        case state.infopedia_rect: msg = "Click to view a catalogue of all enemies!"
        case state.quit_rect: msg = "Click to quit the game!"
        case _ if rect in [assets.jump_rect, assets.dash_right_rect, assets.dash_left_rect, assets.pop_balloon_rect] and not state.waiting_for_key[0]: msg = "Click to set the button mapping!"
        case _ if rect in [assets.jump_rect, assets.dash_right_rect, assets.dash_left_rect, assets.pop_balloon_rect] and state.waiting_for_key[0]: msg = "ESC/MSB to reset to defaults."
        case state.controls_back_rect: msg = "Click to return to the main menu!"
        case state.pause_resume_rect: msg = "Click to resume the game!"
        case state.pause_quit_rect: msg = "Click to return to the main menu!"
        case state.options_controls_rect: msg = "Change control mappings"
        case state.options_difficulty_rect: msg = "Change game difficulty/behaviors"
        case state.options_skins_rect: msg = "Change your player skin"
        case assets.dash_freedom_rect: msg = "Toggle limited dash moment vs free movement"
        case assets.score_thresholds_rect: msg = "Toggle between normal/easy score thresholds (when the next stage happens)"
        case assets.lives_rect: msg = "Click to change your starting lives!"
        case assets.balloon_destruction_rect: msg = "Toggle whether to click to destroy balloons or to press a button"
        case state.crawler_rect: msg = "View Zombie Crawler info"
        case state.head_rect: msg = "View Zombie Head info"
        case state.charger_rect: msg = "View Zombie Charger info"
        case state.bomber_rect: msg = "View Zombie Bomber info"
        case state.imp_rect: msg = "View Zombie Imp info"
        case state.miner_rect: msg = "View Zombie Miner info"
        case state.shield_rect: msg = "View Zombie Shield info"
        case assets.music_rect: msg = "Toggle main menu and gameplay music"
        case assets.sound_fx_rect: msg = "Toggle sound effects (jumping, menu, etc.)"

    if msg == "": return [None, None]
    
    tooltip = add_outline_to_image(add_background_to_text(create_text(msg, "black", 15), "#C5C5C5", 13), 1, (0, 0, 0))

    text = create_text(">>", "#000000", 17)
    tooltip.blit(text, (5, 2))
    tooltip_rect = tooltip.get_rect(bottomleft = pygame.mouse.get_pos())
    assets.screen.blit(tooltip, tooltip_rect)

    return [tooltip, tooltip_rect]


def create_button(x: int, y: int, msg: str, opacity: int=-1, text_size: int=35, padding: int=9, border_size: int=3, selection: bool=False, width: int=-1) -> pygame.Rect:
    """
    Creates a button at a specific location and renders tooltips.

    The button is automatically rendered.

    Args:
        x (int): The x position to display the center of the button
        y (int): The y position to display the center of the button
        msg (str): The message to display in the button
        opacity (int, optional): The opacity to display the text as. Defaults to -1. A value of -1 means it will be shown at full opacity.
        text_size (int, optional): The size of the text. Defaults to 35
        padding (int, optional): The size of the padding around the text. Defaults to 9px
        border_size (int, optional): The border size of the button. Defaults to 3px
        selection (bool, optional): Whether the button is a selection button, which means it changes it's color depending on whether a variable is a value or not
        width (int, optional): Whether the button should have a constant width, and what width should it have. A value of -1 means it will follow the text size. Defaults to -1

    Returns:
        pygame.Rect: The rectangle of the button
    """

    if width != -1: button = add_outline_to_image(add_bg_to_text_width(create_text(msg, "black", text_size), "#717171", width, padding), border_size, (0, 0, 0))
    else: button = add_outline_to_image(add_background_to_text(create_text(msg, "black", text_size), "#717171", padding), border_size, (0, 0, 0))
    if opacity != -1: button.set_alpha(opacity)
    button_rect = button.get_rect(center=(x, y))
    info = render_tooltip(button_rect)
    if info[0] != None:
        if width != -1: button = add_outline_to_image(add_bg_to_text_width(create_text(msg, "black", text_size), "#515151", width, padding), border_size, (0, 0, 0))
        else: button = add_outline_to_image(add_background_to_text(create_text(msg, "black", text_size), "#515151", padding), border_size, (0, 0, 0))
        if opacity != -1: button.set_alpha(opacity)
        button_rect = button.get_rect(center=(x, y))
    if selection and (
        (state.controls_sect == "Controls" and msg == "CONTROLS") or 
        (state.controls_sect == "Difficulty" and msg == "DIFFICULTY") or 
        (state.controls_sect == "Skins" and msg == "SKINS") or
        (state.viewing_enemy == "crawler" and msg == "Crawler") or 
        (state.viewing_enemy == "head" and msg == "Head") or 
        (state.viewing_enemy == "charger" and msg == "Charger") or 
        (state.viewing_enemy == "bomber" and msg == "Bomber") or 
        (state.viewing_enemy == "imp" and msg == "Imp") or 
        (state.viewing_enemy == "miner" and msg == "Miner") or 
        (state.viewing_enemy == "shield" and msg == "Shield")):
        if width != -1: button = add_outline_to_image(add_bg_to_text_width(create_text(msg, "black", text_size), "#515151", width, padding), border_size, (0, 0, 0))
        else: button = add_outline_to_image(add_background_to_text(create_text(msg, "black", text_size), "#515151", padding), border_size, (0, 0, 0))
        if opacity != -1: button.set_alpha(opacity)
        button_rect = button.get_rect(center=(x, y))
    assets.screen.blit(button, button_rect)
    if info[0] != None: assets.screen.blit(info[0], info[1])

    return button_rect

