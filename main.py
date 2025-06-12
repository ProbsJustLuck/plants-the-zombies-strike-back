"""Dino Game in Python

A game similar to the famous Chrome Dino Game, built using pygame-ce.

Author: @SalmanMahmood2, prev intern: @bassemfarid.
Commit: 97aa82ce5b0b74a472db5df1c2b7d8fe4ae3ceb7
"""

# Log load time.
import time
start = time.time();

import pygame
from random import randint

import constants
import state
from assets import *
import assets
import render
import utils
import obstacles.main as obs
import obstacles.zomboss as zomboss

print(f"Load took {time.time() - start: .4f}s")

# Initialize Pygame and create a window
pygame.init()
clock = pygame.time.Clock()

assets.intro_music.play(loops=-1)

while state.running:
    # Poll for events
    for event in pygame.event.get(): utils.event_handler(event)

    if state.is_playing:
        # Pre script vars
        # Update clock times (dumbahh way)
        if state.paused: state.pause_time_add = pygame.time.get_ticks()
        else:
            utils.timer_handler(state.pause_time_add - state.pause_time_old)
            state.pause_time += state.pause_time_add - state.pause_time_old
            state.pause_time_add = pygame.time.get_ticks()
            state.pause_time_old = pygame.time.get_ticks()
        if state.dialogue: state.dialogue_time_add = pygame.time.get_ticks()
        else:
            if not state.skip_reset: utils.timer_handler(state.dialogue_time_add - state.dialogue_time_old)
            else: state.skip_reset = False
            state.dialogue_time += state.dialogue_time_add - state.dialogue_time_old
            state.dialogue_time_add = pygame.time.get_ticks()
            state.dialogue_time_old = pygame.time.get_ticks()
        if state.boosting_score and not state.paused and not state.dialogue: state.boosting_score_add = pygame.time.get_ticks()
        else:
            state.boosting_score_total += state.boosting_score_add - state.boosting_score_old
            state.boosting_score_add = pygame.time.get_ticks()
            state.boosting_score_old = pygame.time.get_ticks()

        # Blit default level assetss
        render.render_background() 
        screen.blit(GROUND_SURF, (0, constants.GROUND_Y))

        state.main_pause_button = render.create_button(20, 23, "||", -1, 30, 6, 1)

        if state.lives > 0: assets.screen.blit(assets.heart, assets.heart.get_rect(topleft = (100, 10)))
        if state.lives > 1: assets.screen.blit(assets.heart, assets.heart.get_rect(topleft = (150, 10)))
        if state.lives > 2: assets.screen.blit(assets.heart, assets.heart.get_rect(topleft = (200, 10)))
        surf = pygame.transform.scale_by(assets.score_booster, 0.9)
        if state.boosting_score: assets.screen.blit(surf, surf.get_rect(topleft = (125, 60)))
        surf = pygame.transform.scale_by(assets.invulnerability, 0.9)
        if state.tmp_invul: assets.screen.blit(surf, surf.get_rect(topleft = (175, 60)))

        # Adjust player's vertical/horizontal location
        if not state.paused:
            assets.player_rect.y += state.players_gravity_speed
            if assets.player_rect.bottom > constants.GROUND_Y:
                assets.player_rect.bottom = constants.GROUND_Y
                state.players_gravity_speed = 0
            elif assets.player_rect.bottom != constants.GROUND_Y:
                state.players_gravity_speed += 1
        if not state.paused and state.dash_freedom == "limited" and state.dashing[0]:
            if state.dashing[2] == "right":
                if state.dashing[1] == 1 and assets.player_rect.left < 245: 
                    assets.player_rect.x += 10
                    if state.dashing[1] == 1 and assets.player_rect.left < 235: assets.player_rect.x += 5
                elif state.dashing[1] == 2 and assets.player_rect.left < 445:
                    assets.player_rect.x += 10
                    if state.dashing[1] == 2 and assets.player_rect.left < 435: assets.player_rect.x += 5
                elif (state.dashing[1] == 2 and assets.player_rect.left == 445) or (state.dashing[1] == 1 and assets.player_rect.left == 245):
                    state.dashing[0] = False
                    state.dashing[2] = "None"
                elif state.dashing[1] == 1 and assets.player_rect.left > 250: state.dashing[1] = 2
                if assets.player_rect.left > 445: assets.player_rect.x = 445
            elif state.dashing[2] == "left":
                if state.dashing[1] == 1 and assets.player_rect.left > 245:
                    assets.player_rect.x -= 10
                    if state.dashing[1] == 1 and assets.player_rect.left > 255: assets.player_rect.x -= 5
                elif state.dashing[1] == 0 and assets.player_rect.left > 25:
                    assets.player_rect.x -= 10
                    if state.dashing[1] == 0 and assets.player_rect.left > 35: assets.player_rect.x -= 5
                elif (state.dashing[1] == 1 and assets.player_rect.left == 245) or (state.dashing[1] == 0 and assets.player_rect.left == 25):
                    state.dashing[0] = False
                    state.dashing[2] = "None"
                elif state.dashing[1] == 1 and assets.player_rect.left < 240: state.dashing[1] = 0
                if assets.player_rect.left < 25: assets.player_rect.x = 25
        elif not state.paused and state.dash_freedom == "free" and state.dashing[0]:
            if state.dashing[2] == "right" and assets.player_rect.left < 545: assets.player_rect.x += 10
            if state.dashing[2] == "left" and assets.player_rect.left > 25: assets.player_rect.x -= 10

        if state.paused:
            # Manually blit objects/obstacles, don't animate
            obs.render_obstacles(state.obstacle_rect_list)
            if assets.explosion_frame != -1: assets.screen.blit(assets.explosion[assets.explosion_frame], assets.explosion[assets.explosion_frame].get_rect(center = (assets.explosion_pos)))
            obs.render_shields()
            render.render_player()
        else:
            # Handle player animation
            render.player_animation()
            # Iterate through all obstacles (movement, collisions, etc.)
            state.obstacle_rect_list = obs.iterate_obstacles(state.obstacle_rect_list)
            # Animate obstacles
            render.handle_animations()
            obs.render_shields()

        if assets.active != "none":
            if not state.paused: assets.powerup_rect.left -= 4
            if assets.active == "score_booster":
                assets.screen.blit(assets.score_booster, assets.powerup_rect)
            elif assets.active == "invulnerability":
                assets.screen.blit(assets.invulnerability, assets.powerup_rect)
            elif assets.active == "lives":
                assets.screen.blit(assets.lives_powerup, assets.powerup_rect)
            
            if assets.player_rect.colliderect(assets.powerup_rect):
                assets.powerup_rect.left = -40
                if assets.active == "score_booster":
                    state.boosting_score = True
                    state.boosting_score_frames = pygame.time.get_ticks()
                elif assets.active == "invulnerability":
                    state.tmp_invul = True
                    state.tmp_invul_frames = pygame.time.get_ticks()
                elif assets.active == "lives":
                    if state.lives < 3: state.lives += 1
                assets.active = "none"
            if assets.powerup_rect.left < -40:
                assets.active = "none"

        # Stage handler
        zomboss.check_stage(state.score // 100)
        # Typewriter handler
        if 0 < len(state.tw_queries):
            state.dialogue = True
            assets.timers["next_obstacle_spawn"] = 0
            
            state.tw_done = zomboss.typewrite(state.tw_queries[0], state.tw_skipped)
            if state.tw_done and not state.tw_waiting and not state.tw_continue: 
                state.tw_waiting = True
                pygame.time.set_timer(assets.zomboss_typewriter, 2000, 1)
            elif not state.tw_waiting and not state.tw_continue:
                state.tw_waiting = False
                pygame.time.set_timer(assets.zomboss_typewriter, 0)
        
        # Spawn enemies
        if pygame.time.get_ticks() >= assets.timers["next_obstacle_spawn"] and assets.timers["next_obstacle_spawn"] != 0 and not state.paused: 
            num = randint(0, len(obs.spawnables)-1)

            if obs.obstacles[obs.spawnables[num]]["enemy_count"] < obs.obstacles[obs.spawnables[num]]["max_enemies"]:
                obs.spawn_obstacle(obs.spawnables[num], randint(825, 1025))
            else:
                assets.timers["next_obstacle_spawn"] = pygame.time.get_ticks() + 500

        # Display the score
        state.score = render.display_score(screen, state.start_time)

        if state.hurt_fx:
            surf = pygame.Surface((800, 400))
            surf.fill("red")
            surf.set_alpha(60)
            assets.screen.blit(surf, surf.get_rect(topleft = (0, 0)))

        # Pause menu
        if state.paused:
            assets.blurred_screen.blit(assets.screen, (0, 0))
            blur = pygame.transform.box_blur(assets.blurred_screen, 3)
            assets.screen.blit(blur, blur.get_rect(topleft = (0, 0)))

            screen.blit(assets.see_through, assets.see_through_rect)
            screen.blit(assets.pause_text, assets.pause_text.get_rect(center = (400, 130)))
            state.pause_resume_rect = render.create_button(400, 190, "RESUME", -1, 35)
            state.pause_quit_rect = render.create_button(400, 240, "QUIT", -1, 35)
            

        # Debug info
        if state.debug_mode:
            assets.coords_text = game_font.render(str(pygame.mouse.get_pos()), False, "Black")
            assets.screen.blit(assets.coords_text, assets.coords_text.get_rect(topright = (790, 10)))

            assets.timer_text = game_font.render(str(assets.timers["next_obstacle_spawn"]) + ", " + str(assets.timers["next_obstacle_spawn"] // 100), False, "Black")
            assets.screen.blit(assets.timer_text, assets.timer_text.get_rect(topright = (790, 20)))

            assets.paused_text = game_font.render(str(state.paused), False, "Black")
            assets.screen.blit(assets.paused_text, assets.paused_text.get_rect(topright = (790, 30)))

            assets.game_ticks_text = game_font.render(str(pygame.time.get_ticks()) + ", " + f"{clock.get_fps(): .2f}" + ", " + str(state.lives) + ", " + str(state.boosting_score) + ", " + str(state.tmp_invul), False, "Black")
            assets.screen.blit(assets.game_ticks_text, assets.game_ticks_text.get_rect(topright = (790, 40)))

            text = game_font.render(str(state.dashing) + " " + str(assets.player_rect.left), False, "Black")
            assets.screen.blit(text, text.get_rect(topright = (790, 50)))
    # When game is over, display game over message
    else:
        if state.score == 0 and not state.controls_menu and not state.infopedia_menu:
            render.display_start_screen()
        if state.score == 0 and state.controls_menu and not state.infopedia_menu:
            render.display_controls_screen()
        if state.score == 0 and state.infopedia_menu and not state.controls_menu:
            render.display_infopedia()
        elif state.render_screen and state.score != 0:
            state.render_screen = False
            render.display_end_screen()

    # flip the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # Limits game loop to 60 FPS

pygame.quit()
