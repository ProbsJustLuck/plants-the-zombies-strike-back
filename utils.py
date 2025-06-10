# A utility file for main.py, containing random functions and assets that don't fit into other subfiles

import pygame

from random import randint

import constants
import assets
import state
import obstacles.main as obs


def event_handler(event) -> None:
    """
    Handles events detected by pygame.

    Depending on the event type and event info, it will execute certain commands.

    Args:
        event (pygame.event.Event): A Pygame event object to handle.
    
    Returns:
        None
    """

    # pygame.QUIT --> user clicked X to close your window
    if event.type == pygame.QUIT:
        state.running = False

    elif state.is_playing:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and not state.paused:
                if state.tw_done and state.dialogue:
                    state.tw_queries.pop(0)
                    state.tw_counter = 0
                    state.tw_active_message = 0
                    state.tw_skipped = False
                    state.tw_waiting = False
                    state.tw_continue = False
                    pygame.time.set_timer(assets.zomboss_typewriter, 0)
                    state.tw_done = False
                    if 0 == len(state.tw_queries): 
                        state.dialogue = False
                        if state.dialogue_time_old < state.pause_time_old:
                            state.pause_time_add = pygame.time.get_ticks()
                            state.pause_time_old = pygame.time.get_ticks()
                        else:
                            state.dialogue_time_add = pygame.time.get_ticks()
                            state.dialogue_time_old = pygame.time.get_ticks()
                        state.skip_reset = True
                        assets.timers["next_obstacle_spawn"] = pygame.time.get_ticks() + 5500
                        match state.current_stage:
                            case 1: obs.spawn_obstacle("zombie_head", 850)
                            case 2: obs.spawn_obstacle("zombie_charger", 850)
                            case 3: obs.spawn_obstacle("zombie_imp", 850)
                            case 4: obs.spawn_obstacle("zombie_bomber", 850)
                            case 5: obs.spawn_obstacle("zombie_miner", 850)
                            case 6: obs.spawn_obstacle("zombie_shield", 850)
                            case _: pass
                elif state.dialogue:
                    state.tw_skipped = True
            elif event.key == pygame.K_SLASH:
                print("Debug line!")
            elif event.key == pygame.K_ESCAPE:
                if state.paused:
                    state.paused = False
                    pygame.mixer.unpause()
                    if state.dialogue_time_old < state.pause_time_old:
                        state.pause_time_add = pygame.time.get_ticks()
                        state.pause_time_old = pygame.time.get_ticks()
                    else:
                        state.dialogue_time_add = pygame.time.get_ticks()
                        state.dialogue_time_old = pygame.time.get_ticks()
                else:
                    state.paused = True
                    pygame.mixer.pause()
            elif event.key == state.keys["jump"]:
                if assets.player_rect.bottom >= constants.GROUND_Y and not state.paused: # When the player jumps
                    state.players_gravity_speed = constants.JUMP_GRAVITY_START_SPEED
                    assets.player_jump_sound.play()
            elif event.key == state.keys["dash_right"]:
                if state.dash_freedom == "limited" and state.dashing[1] < 2:
                    state.dashing[0] = True
                    state.dashing[1] += 1
                    state.dashing[2] = "right"
                elif state.dash_freedom == "free" and state.dashing[2] != "right":
                    state.dashing[0] = True
                    state.dashing[2] = "right"
            elif event.key == state.keys["dash_left"]:
                if state.dash_freedom == "limited" and state.dashing[1] > 0:
                    state.dashing[0] = True
                    state.dashing[1] -= 1
                    state.dashing[2] = "left"
                elif state.dash_freedom == "free" and state.dashing[2] != "left":
                    state.dashing[0] = True
                    state.dashing[2] = "left"
            elif event.key == state.keys["pop_balloon"]:
                if state.balloon_destruction == "key":
                    for rect in state.obstacle_rect_list:
                        if rect[1] == "zombie_bomber": obs.pop_bomber(rect)
        elif event.type == pygame.KEYUP:
            if event.key == state.keys["dash_right"]:
                if state.dash_freedom == "free" and state.dashing[2] == "right":
                    state.dashing[0] = False
                    state.dashing[2] = "None"
            elif event.key == state.keys["dash_left"]:
                if state.dash_freedom == "free" and state.dashing[2] == "left":
                    state.dashing[0] = False
                    state.dashing[2] = "None"
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if not state.paused:    
                for i in range(len(state.obstacle_rect_list) -1, -1, -1):
                    if len(state.obstacle_rect_list) == 0: break
                    if state.obstacle_rect_list[i][1] == "zombie_bomber":
                        if state.obstacle_rect_list[i][0].collidepoint(pygame.mouse.get_pos()) and state.balloon_destruction == "click": obs.pop_bomber(state.obstacle_rect_list[i])
            if state.paused:
                mouse = pygame.mouse.get_pos()

                if state.pause_resume_rect != None and state.pause_resume_rect.collidepoint(mouse):
                    state.paused = False
                    pygame.mixer.unpause()
                    if state.dialogue_time_old < state.pause_time_old:
                        state.pause_time_add = pygame.time.get_ticks()
                        state.pause_time_old = pygame.time.get_ticks()
                    else:
                        state.dialogue_time_add = pygame.time.get_ticks()
                        state.dialogue_time_old = pygame.time.get_ticks()
                elif state.pause_quit_rect != None and state.pause_quit_rect.collidepoint(mouse):
                    state.start_time = pygame.time.get_ticks()
                    state.pause_time = 0
                    state.dialogue_time = 0
                    state.boosting_score_total = 0
                    state.pause_time_add = pygame.time.get_ticks()
                    state.pause_time_old = pygame.time.get_ticks()
                    state.dialogue_time_add = pygame.time.get_ticks()
                    state.dialogue_time_old = pygame.time.get_ticks()
                    state.boosting_score_add = pygame.time.get_ticks()
                    state.boosting_score_old = pygame.time.get_ticks()
                    update_score()

                    state.is_playing = False
                    state.dialogue = False
                    state.paused = False
                    assets.player_rect.bottomleft = (25, 300)
                    state.players_gravity_speed = 0
                    assets.explosion_frame = -1

                    state.dashing[0] = False
                    state.dashing[1] = 0
                    state.dashing[2] = "None"

                    assets.level_main.fadeout(constants.MUSIC_FADE_TIME)
                    assets.intro_music.play(loops=-1, fade_ms=constants.MUSIC_FADE_TIME)

                    state.obstacle_rect_list.clear()
                    for key in obs.obstacles:
                        # Reset all obstacles
                        obs.reset_obstacles(key, 1)

        elif event.type == assets.zomboss_typewriter: # Handle "enter to continue" text
            state.tw_continue = True
    else:
        # When player wants to play again by pressing SPACE
        if state.controls_menu:
            if event.type == pygame.MOUSEBUTTONDOWN and not state.waiting_for_key[0]:
                mouse_pos = pygame.mouse.get_pos()
                if state.controls_sect == "Controls":
                    if assets.jump_rect.collidepoint(mouse_pos):
                        state.waiting_for_key[0] = True
                        state.waiting_for_key[1] = "jump"
                    elif assets.dash_right_rect.collidepoint(mouse_pos):
                        state.waiting_for_key[0] = True
                        state.waiting_for_key[1] = "dash_right"
                    elif assets.dash_left_rect.collidepoint(mouse_pos):
                        state.waiting_for_key[0] = True
                        state.waiting_for_key[1] = "dash_left"
                    elif assets.pop_balloon_rect.collidepoint(mouse_pos):
                        state.waiting_for_key[0] = True
                        state.waiting_for_key[1] = "pop_balloon"
                elif state.controls_sect == "Difficulty":
                    if assets.dash_freedom_rect.collidepoint(mouse_pos):
                        if state.dash_freedom == "limited": state.dash_freedom = "free"
                        elif state.dash_freedom == "free": state.dash_freedom = "limited"
                    elif assets.score_thresholds_rect.collidepoint(mouse_pos):
                        if state.score_thresholds == "normal":
                            state.score_thresholds = "easy"
                            constants.STAGE_THRESHOLDS = [60, 120, 180, 240, 300, 360]
                        else:
                            state.score_thresholds = "normal"
                            constants.STAGE_THRESHOLDS = [210, 360, 650, 800, 1200, 1500]
                    elif assets.balloon_destruction_rect.collidepoint(mouse_pos):
                        if state.balloon_destruction == "click": state.balloon_destruction = "key"
                        else: state.balloon_destruction = "click"
                    elif assets.lives_rect.collidepoint(mouse_pos):
                        state.starting_lives += 1
                        if state.starting_lives == 4:
                            state.starting_lives = 1
                elif state.controls_sect == "Skins":
                    if state.sunflower_rect != None and state.sunflower_rect.collidepoint(mouse_pos):
                        state.current_skin = "sunflower"
                    elif state.carrot_rect != None and state.carrot_rect.collidepoint(mouse_pos):
                        state.current_skin = "carrot"
                    elif state.banana_rect != None and state.banana_rect.collidepoint(mouse_pos):
                        state.current_skin = "banana"
                    elif state.strawberry_rect != None and state.strawberry_rect.collidepoint(mouse_pos):
                        state.current_skin = "strawberry"
                if state.controls_back_rect != None and state.controls_back_rect.collidepoint(mouse_pos):
                    state.controls_menu = False
                elif state.options_difficulty_rect != None and state.options_controls_rect.collidepoint(mouse_pos):
                    state.controls_sect = "Controls"
                elif state.options_difficulty_rect != None and state.options_difficulty_rect.collidepoint(mouse_pos):
                    state.controls_sect = "Difficulty"
                elif state.options_skins_rect != None and state.options_skins_rect.collidepoint(mouse_pos):
                    state.controls_sect = "Skins"
            elif state.waiting_for_key[0] and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    reset_keys()
                    state.waiting_for_key[0] = False
                    state.waiting_for_key[1] = "None"
                else:
                    set_key(state.waiting_for_key[1], event.key)
                    state.waiting_for_key[0] = False
                    state.waiting_for_key[1] = "None"
            elif state.waiting_for_key[0] and event.type == pygame.MOUSEBUTTONDOWN:
                reset_keys()
                state.waiting_for_key[0] = False
                state.waiting_for_key[1] = "None"
        elif event.type == pygame.KEYDOWN:
            if event.key == state.keys["jump"]: start_game()
        elif event.type == pygame.MOUSEBUTTONDOWN and state.score == 0:
            mouse_pos = pygame.mouse.get_pos()
            if state.start_game_rect != None and state.start_game_rect.collidepoint(mouse_pos): 
                assets.start_opacity = 255
                start_game()
            elif state.controls_rect != None and state.controls_rect.collidepoint(mouse_pos): 
                state.controls_menu = True
                assets.start_opacity = 255
            elif state.quit_rect != None and state.quit_rect.collidepoint(mouse_pos): state.running = False


def update_score() -> int:
    """
    Calculates and returns the current score.

    This function uses the current pause time and current dialogue time and subtracts from the current time in ticks, and returns the calculated score.

    Args:
        None

    Returns:
        int: The calculated score.
    """

    state.score = pygame.time.get_ticks() - state.start_time - state.pause_time - state.dialogue_time - max((state.pause_time_add - state.pause_time_old), (state.dialogue_time_add - state.dialogue_time_old)) + (state.boosting_score + (state.boosting_score_add - state.boosting_score_old))
    return state.score


def timer_handler(pause_time: int) -> None:
    """
    Adds pause time to all timers.

    Args:
        pause_time (int): The time in milliseconds that the user was paused for.

    Returns:
        None
    """

    if pause_time < 0: return
    for asset in assets.timer_list:
        assets.timers[asset] += pause_time
    state.invulnerability_frames += pause_time
    assets.last_powerup_spawn += pause_time
    state.boosting_score_frames += pause_time
    state.tmp_invul_frames += pause_time


def start_game() -> None:
    # Properly reset everything
    state.is_playing = True
    state.render_screen = True
    state.lives = state.starting_lives

    state.pause_time = 0
    state.dialogue_time = 0
    state.boosting_score_total = 0
    state.dialogue = False
    state.paused = False

    state.dashing[0] = False
    state.dashing[1] = 0
    state.dashing[2] = "None"
    
    state.current_stage = 0
    state.start_time = pygame.time.get_ticks()
    state.tw_queries.clear()
    state.pause_time_add = pygame.time.get_ticks()
    state.pause_time_old = pygame.time.get_ticks()
    state.dialogue_time_add = pygame.time.get_ticks()
    state.dialogue_time_old = pygame.time.get_ticks()
    state.boosting_score_add = pygame.time.get_ticks()
    state.boosting_score_old = pygame.time.get_ticks()
    update_score()

    obs.spawnables.clear()
    obs.spawnables.append("zombie_crawler")
    for key in obs.obstacles:
            obs.obstacles[key]["cooldown"] = 3000

    assets.timers["next_obstacle_spawn"] = pygame.time.get_ticks() + constants.OBSTACLE_SPAWN_TIME

    assets.intro_music.fadeout(constants.MUSIC_FADE_TIME)
    assets.level_main.play(loops=-1, fade_ms=constants.MUSIC_FADE_TIME)


def reset_keys():
    if state.waiting_for_key[1] == "jump": set_key("jump", constants.DEFAULT_JUMP_KEY)
    elif state.waiting_for_key[1] == "dash_right": set_key("dash_right", constants.DEFAULT_DASH_RIGHT_KEY)
    elif state.waiting_for_key[1] == "dash_left": set_key("dash_left", constants.DEFAULT_DASH_LEFT_KEY)


def set_key(key: str, value: int) -> None:
    old = state.keys[key]
    state.keys[key] = value
    for item in state.keys:
        if item == key: continue
        elif state.keys[item] == value:
            state.keys[item] = old
            return
    

