# Contains a handful of functions relating to obstacles in the game, such as spawning them, resetting them, and killing the player

import state
from assets import *
import assets
import constants
from random import randint
from math import sin

# Define obstacles
obstacles = {
    "zombie_head": {
        "name": "zombie_head",
        "surf": assets.zombie_head_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y - 80,
        "animation_cooldown": 100,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 100
    },
    "zombie_crawler": {
        "name": "zombie_crawler",
        "surf": assets.zombie_crawler_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y,
        "animation_cooldown": 150,
        "cooldown": 3000,
        "enemy_count": 0, # Internal
        "max_enemies": 100
    },
    "zombie_charger": {
        "name": "zombie_charger",
        "surf": assets.zombie_charger_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y,
        "animation_cooldown": 200,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 1, 
        "move_speed": 0, # Internal
        "wait_time": 0
    },
    "zombie_bomber": {
        "name": "zombie_bomber",
        "surf": assets.zombie_bomber_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y - 150,
        "animation_cooldown": 850,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 1, 
        "lives": 3, # Internal
        "hover": 0 # Internal
    },
    "zombie_imp": {
        "name": "zombie_imp",
        "surf": assets.zombie_imp_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y,
        "animation_cooldown": 1500,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 2,
        "speed": 0 # Internal
    },
    "zombie_miner": {
        "name": "zombie_miner",
        "surf": assets.zombie_miner_walk[1],
        "index": 2, # Internal
        "height": constants.GROUND_Y,
        "animation_cooldown": 300,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 100
    },
    "zombie_shield": {
        "name": "zombie_shield",
        "surf": assets.zombie_shield_walk[0],
        "index": 0, # Internal
        "height": constants.GROUND_Y,
        "animation_cooldown": 100,
        "cooldown": 1400,
        "enemy_count": 0, # Internal
        "max_enemies": 100
    }
}

spawnables = [] # Internal


def iterate_obstacles(obstacle_list) -> list:
    """
    Iterate through an obstacle list and perform actions on them.

    Actions include adding enemies, removing enemies, and changing properties of them.

    Args:
        obstacle_list (list[[pygame.Rect, str]]): The obstacle list to iterate over

    Returns:
        list: The new obstacle list after items were added/removed/changed
    """
    if obstacle_list:
        new_list = []
        for i in range(len(obstacle_list)):
            rect = obstacle_list[i][0]
            name = obstacle_list[i][1]

            # Move obstacles
            if name in ["zombie_head", "zombie_crawler"]: obstacle_list[i][0].x -= 5
            elif name == "zombie_charger":
                if rect.x > 712: obstacle_list[i][0].x -= 2
                elif rect.x > 710 and obstacles[name]["wait_time"] < 50: obstacles[name]["wait_time"] += 1
                elif rect.x > 710 and obstacles[name]["wait_time"] >= 50: 
                    obstacle_list[i][0].x -= 1
                    if obstacles[name]["move_speed"] == 0:
                        obstacles["zombie_charger"]["index"] = 1
                        state.obstacle_rect_list[i][0].y = constants.GROUND_Y - 70
                        obstacles["zombie_charger"]["surf"] = assets.zombie_charger_walk[obstacles["zombie_charger"]["index"]]
                        screen.blit(obstacles["zombie_charger"]["surf"], rect)
                elif rect.x <= 710: 
                    obstacle_list[i][0].x -= 20 * (min(obstacles["zombie_charger"]["move_speed"] / 50, 1) ** 2) # a nice exponential function
                    obstacles["zombie_charger"]["move_speed"] += 1
                    obstacles["zombie_charger"]["animation_cooldown"] -= 1
            elif name == "zombie_bomber":
                if rect.x > 800: obstacle_list[i][0].x -= 3
                elif obstacles[name]["hover"] % 3 == 0: obstacle_list[i][0].x -= 1

                obstacles[name]["hover"] += 1
                obstacle_list[i][0].y = (obstacles[name]["height"]) + sin(obstacles[name]["hover"] * 0.05) * 10
            elif name == "zombie_imp":
                if rect.bottom < constants.GROUND_Y:
                    obstacle_list[i][0].x -= 5
                    obstacles["zombie_imp"]["surf"] = assets.zombie_imp_walk[1]
                else:
                    obstacles["zombie_imp"]["surf"] = assets.zombie_imp_walk[0]
                if obstacle_list[i][0].bottom < constants.GROUND_Y and obstacles["zombie_imp"]["speed"] > 0: obstacle_list[i][0].y += obstacles["zombie_imp"]["speed"]
                if obstacles["zombie_imp"]["speed"] < 0: obstacle_list[i][0].y += obstacles["zombie_imp"]["speed"]
                if obstacle_list[i][0].bottom > constants.GROUND_Y: obstacle_list[i][0].bottom = constants.GROUND_Y
            elif name == "zombie_miner":
                if not obstacle_list[i][4]: 
                    obstacle_list[i][0].x -= 3
                    if obstacle_list[i][0].x < obstacle_list[i][2]: 
                        obstacle_list[i][4] = True
                        obstacle_list[i][5] = pygame.time.get_ticks()
                    x, y = obstacle_list[i][0].midbottom
                    screen.blit(assets.zombie_miner_walk[0], assets.zombie_miner_walk[0].get_rect(midbottom = (x, y + 5)))
                    new_list.append(obstacle_list[i])
                    continue
                else:
                    if pygame.time.get_ticks() - obstacle_list[i][5] > 1500:
                        obstacle_list[i][3] = True
                        obstacle_list[i][0].x -= 5
                    if not obstacle_list[i][3] and (pygame.time.get_ticks() - obstacle_list[i][5]) % 400 < 200:
                        x, y = obstacle_list[i][0].midbottom
                        screen.blit(assets.zombie_miner_walk[1], assets.zombie_miner_walk[1].get_rect(midbottom = (x, y + 5)))
                        new_list.append(obstacle_list[i])
                        continue
                    elif not obstacle_list[i][3] and (pygame.time.get_ticks() - obstacle_list[i][5]) % 400 >= 200:
                        x, y = obstacle_list[i][0].midbottom
                        screen.blit(assets.zombie_miner_walk[0], assets.zombie_miner_walk[0].get_rect(midbottom = (x, y + 5)))
                        new_list.append(obstacle_list[i])
                        continue
            elif name == "zombie_shield":
                obstacle_list[i][0].x -= 1

            # Handle collisions (if the player is hit)
            if rect.colliderect(assets.player_hitbox) and name != "zombie_shield":
                if state.lives > 1 and not state.invulnerable and not state.tmp_invul:
                    state.hurt_fx = True
                    state.lives -= 1
                    state.invulnerable = True
                    state.invulnerability_frames = pygame.time.get_ticks()
                if not state.invulnerable and not state.tmp_invul:
                    state.last_killed_by = name
                    kill_player()
                    return []
            
            # Delete obstacle if the item is offscreen
            if rect.x > -150 and obstacle_list[i][0].top < constants.GROUND_Y: new_list.append(obstacle_list[i])
            else: # If it was deleted...
                reset_obstacles(name, 2)

            # Blit the obstacle onscreen                 
            if name != "zombie_shield": screen.blit(obstacles[name]["surf"], obstacle_list[i][0])
        return new_list
    else: return []


def render_shields() -> None:
    """
    Helper function to render shields around zombie shields.

    Args:
        None
    
    Returns:
        None
    """

    for i in range(len(state.obstacle_rect_list)):
        if state.obstacle_rect_list[i][1] == "zombie_shield":
            # First create at a very small size to pixelate it, then increase the size to the one we want
            BASE_SIZE = 16
            SCALE = 16

            tiny = pygame.Surface((BASE_SIZE, BASE_SIZE), pygame.SRCALPHA) # Needs this flag or else it isn't transparent
            tiny.fill((0,0,0,0))  

            pygame.draw.ellipse(tiny, (101,101,101,220), tiny.get_rect())

            pixel_circle = pygame.transform.scale(tiny, (BASE_SIZE * SCALE, BASE_SIZE * SCALE))

            screen.blit(pixel_circle, pixel_circle.get_rect(center = state.obstacle_rect_list[i][0].center))
            screen.blit(obstacles["zombie_shield"]["surf"], state.obstacle_rect_list[i][0]) 


def render_obstacles(obstacle_list) -> None:
    """
    Helper function to only render obstacles on screen

    Args:
        None
    
    Returns:
        None
    """
    if obstacle_list:
        for i in range(len(obstacle_list)): 
            if obstacle_list[i][1] == "zombie_miner" and not obstacle_list[i][3]:
                screen.blit(assets.zombie_miner_walk[0], obstacle_list[i][0])
                continue
            screen.blit(obstacles[obstacle_list[i][1]]["surf"], obstacle_list[i][0])


def reset_obstacles(name: str, type: int=0) -> None:
    """
    Takes the name of an obstacle and resets it's properties.

    Args:
        name (str): The name of the obstacle to reset
        type (int, optional): The type of reset to perform\n
            0: No extra functionality\n
            1: Resets obstacle count to 0\n
            2: Decreases obstacle count by 1
    
    Returns:
        None
    """
    if type == 1:
        obstacles[name]["enemy_count"] = 0
    elif type == 2:
        obstacles[name]["enemy_count"] -= 1

    if name == "zombie_charger": 
        obstacles[name]["move_speed"] = 0
        obstacles[name]["wait_time"] = 0
        obstacles[name]["animation_cooldown"] = 200
        obstacles[name]["index"] = 0
        obstacles[name]["surf"] = assets.zombie_charger_walk[0]
    if name == "zombie_bomber":
        obstacles[name]["lives"] = 3
        obstacles[name]["hover"] = 0
        obstacles[name]["index"] = 0
        obstacles[name]["surf"] = assets.zombie_bomber_walk[0]
    if name == "zombie_imp":
        obstacles[name]["speed"] = 0


def spawn_obstacle(name: str, spawn_location: int) -> None:
    """
    Spawn an obstacle at a specific location.

    Args:
        name (str): The name of the obstacle to spawn
        spawn_location (tuple[x, y]): The location of the obstacle to spawn.

    Returns:
        None 
    """
    dict_item = obstacles[name]
    assets.timers["next_obstacle_spawn"] = pygame.time.get_ticks() + dict_item["cooldown"]
    if name == "zombie_miner":
        state.obstacle_rect_list.append([assets.zombie_miner_walk[2].get_rect(bottomleft=(spawn_location, dict_item["height"])), dict_item["name"], randint(320, 580), False, False, 0])
        # rect, name, burrow_pos, out_of_ground, waiting_for_popup, burrow_time 
        return

    enemy = [dict_item["surf"].get_rect(bottomleft=(spawn_location, dict_item["height"])), dict_item["name"]]
    state.obstacle_rect_list.append(enemy)
    dict_item["enemy_count"] += 1


def pop_bomber(item: pygame.Rect) -> None:
    """
    Helper function to pop the current zombie bomber on screen.

    Args:
        item (pygame.Rect): The rectangle of the zombie bomber.

    Returns:
        None
    """
    assets.pop.play()

    obstacles["zombie_bomber"]["lives"] -= 1
    if obstacles["zombie_bomber"]["lives"] == 0:
        # Explode.
        assets.explosion_frame = 0
        assets.timers["explosion"] = pygame.time.get_ticks() + constants.EXPLOSION_TICKS_PER_FRAME

        reset_obstacles("zombie_bomber", 2)    
        assets.explosion_pos = item[0].center

        rect = assets.explosion[assets.explosion_frame].get_rect(center = (assets.explosion_pos))
        for i in range(len(state.obstacle_rect_list) - 1, -1, -1):
            obstacle = state.obstacle_rect_list[i]
            if obstacle[1] != "zombie_bomber" and state.obstacle_rect_list[i][0].colliderect(rect):
                reset_obstacles(obstacle[1], 2)
                state.obstacle_rect_list.pop(i)
        state.obstacle_rect_list.remove(item)
        obstacles["zombie_bomber"]["surf"] = assets.zombie_bomber_walk[obstacles["zombie_bomber"]["index"]]
        return
    index = obstacles["zombie_bomber"]["index"]

    if index == 0: obstacles["zombie_bomber"]["index"] = 2
    elif index == 2: obstacles["zombie_bomber"]["index"] = 4
    elif index == 1: obstacles["zombie_bomber"]["index"] = 3
    elif index == 3: obstacles["zombie_bomber"]["index"] = 5
    obstacles["zombie_bomber"]["surf"] = assets.zombie_bomber_walk[obstacles["zombie_bomber"]["index"]]


def kill_player() -> None:
    """
    Kill the player and reset most variables.

    Args:
        None
    
    Returns:
        None
    """

    state.is_playing = False
    state.dialogue = False
    state.paused = False
    assets.player_rect.bottomleft = (25, 300)
    state.players_gravity_speed = 0
    assets.explosion_frame = -1

    state.dashing[0] = False
    state.dashing[1] = 0
    state.dashing[2] = "None"

    state.score = pygame.time.get_ticks() - state.start_time - state.pause_time - state.dialogue_time - max((state.pause_time_add - state.pause_time_old), (state.dialogue_time_add - state.dialogue_time_old)) + (state.boosting_score_total + (state.boosting_score_add - state.boosting_score_old))

    assets.level_main.fadeout(constants.MUSIC_FADE_TIME)
    assets.intro_music.play(loops=-1, fade_ms=constants.MUSIC_FADE_TIME)

    assets.powerup_rect.left = -40
    state.obstacle_rect_list.clear()
    for key in obstacles:
        # Reset all obstacles
        reset_obstacles(key, 1)

