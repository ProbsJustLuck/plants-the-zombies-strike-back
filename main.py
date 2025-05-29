"""Dino Game in Python

A game similar to the famous Chrome Dino Game, built using pygame-ce.
Made by intern: @bassemfarid, no one or nothing else. 🤖
"""

import pygame
import random

import constants
import assets
import render

def obstacle_movement(obstacle_list):
    if obstacle_list:
        new_list = []
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5

            # Handle collisions
            if obstacle_rect.colliderect(assets.player_rect):
                global is_playing, players_gravity_speed

                is_playing = False
                assets.player_rect.midbottom = (80, 300)
                players_gravity_speed = 0

                assets.level_main.fadeout(constants.MUSIC_FADE_TIME)
                assets.intro_music.play(loops=-1, fade_ms=constants.MUSIC_FADE_TIME)

                return []
            
            # Delete obstacle if the item is offscreen
            if obstacle_rect.x > -100: new_list.append(obstacle_rect)

            # Blit the obstacle onscreen
            if obstacle_rect.bottom == constants.GROUND_Y: assets.screen.blit(assets.egg_surf, obstacle_rect)
            else: assets.screen.blit(assets.zombie_head_surf, obstacle_rect)
        return obstacle_list
    else: return []

def player_animation():
    if assets.player_rect.bottom < 300:
        assets.player_surf = assets.player_jump
    else:
        assets.player_index += 0.1
        if assets.player_index >= len(assets.player_walk): assets.player_index = 0
        assets.player_surf = assets.player_walk[int(assets.player_index)]

# Initialize Pygame and create a window
pygame.init()
clock = pygame.time.Clock()
running = True  # Pygame main loop, kills pygame when False

# Game state variables
is_playing = False  # Whether in game or in menu
players_gravity_speed = 0  # The current speed at which the player falls
score = 0 # Starting score (keep at 0)

# Handle start time
start_time = 0

# Timer
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1200)

zombie_head_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(zombie_head_animation_timer, 100)

egg_animation_timer = pygame.USEREVENT + 3
pygame.time.set_timer(egg_animation_timer, 400)

assets.intro_music.play(loops=-1)

while running:
    # Poll for events
    for event in pygame.event.get():
        # pygame.QUIT --> user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False

        elif is_playing:
            # When player wants to jump by pressing SPACE
            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_SPACE
                or event.type == pygame.MOUSEBUTTONDOWN
            ) and assets.player_rect.bottom >= constants.GROUND_Y:
                players_gravity_speed = constants.JUMP_GRAVITY_START_SPEED
                assets.player_jump_sound.set_volume(0.15)
                assets.player_jump_sound.play()
            elif event.type == obstacle_timer: # Handle spawning obstacles
                if random.randint(0, 2):
                    assets.obstacle_rect_list.append(assets.egg_surf.get_rect(bottomleft=(random.randint(900, 1100), constants.GROUND_Y)))
                else:
                    assets.obstacle_rect_list.append(assets.zombie_head_surf.get_rect(bottomleft=(random.randint(900, 1100), constants.GROUND_Y - 80)))
            elif event.type == zombie_head_animation_timer:
                if assets.zombie_head_index == 0: assets.zombie_head_index = 1
                else: assets.zombie_head_index = 0
                assets.zombie_head_surf = assets.zombie_head_walk[assets.zombie_head_index]
            elif event.type == egg_animation_timer:
                if assets.egg_index == 0: assets.egg_index = 1
                else: assets.egg_index = 0
                assets.egg_surf = assets.egg_walk[assets.egg_index]
        else:
            # When player wants to play again by pressing SPACE
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                is_playing = True
                start_time = pygame.time.get_ticks()
                assets.intro_music.fadeout(constants.MUSIC_FADE_TIME)
                assets.level_main.play(loops=-1, fade_ms=constants.MUSIC_FADE_TIME)

    if is_playing:
        assets.screen.fill("purple")  # Wipe the assets.screen

        # Blit the level assets
        assets.screen.blit(assets.SKY_SURF, (0, 0))
        assets.screen.blit(assets.GROUND_SURF, (0, constants.GROUND_Y))
        score = render.display_score(assets.screen, start_time)

        # Adjust player's vertical location then blit it
        assets.player_rect.y += players_gravity_speed
        if assets.player_rect.bottom > constants.GROUND_Y:
            assets.player_rect.bottom = constants.GROUND_Y
            players_gravity_speed = 0
        elif assets.player_rect.bottom != constants.GROUND_Y:
            players_gravity_speed += 1.25
        player_animation()
        assets.screen.blit(assets.player_surf, assets.player_rect)

        # Enemy logic
        assets.obstacle_rect_list = obstacle_movement(assets.obstacle_rect_list)

        # a
        pygame.draw.ellipse(assets.screen, "Gold", pygame.Rect(pygame.mouse.get_pos()[0] - 50, pygame.mouse.get_pos()[1] - 50, 100, 100))

    # When game is over, display game over message
    else:
        assets.screen.fill("black")
        assets.screen.blit(assets.player_stare, assets.player_stare_rect)

        if score == 0:
            assets.screen.blit(assets.game_name, assets.game_name_rect)
            game_message = pygame.transform.scale_by(assets.game_font.render("Press space to start!", False, "Green"), 0.8)
            game_message_rect = game_message.get_rect(center = (400, 300))
            assets.screen.blit(game_message, game_message_rect)
        else:
            text = pygame.transform.scale_by(assets.game_font.render("Game Over!", False, "Green"), 1.5)
            text_rect = text.get_rect(center = (400, 80))
            assets.screen.blit(text, text_rect)

            text = pygame.transform.scale_by(assets.game_font.render(f"Score: {score // 100}", False, "Green"), 0.8)
            text_rect = text.get_rect(center = (400, 300))
            assets.screen.blit(text, text_rect)

    # flip the display to put your work on assets.screen
    pygame.display.flip()

    clock.tick(60)  # Limits game loop to 60 FPS

pygame.quit()
