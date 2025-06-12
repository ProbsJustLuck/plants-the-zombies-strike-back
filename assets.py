# Contains all assets used in the game, so we don't lag it out by loading assets every frame
# ALL PIXABAY STUFF COME FROM THIS LICENSE: https://pixabay.com/service/license-summary/ (freeuse)

import pygame
import constants
from state import *
from random import randint

screen = pygame.display.set_mode((800, 400))
blurred_screen = pygame.Surface((800, 400))

#region Fonts
pygame.mixer.init()
pygame.font.init()
game_font = pygame.font.Font("assets/font/Pixeltype.ttf", 20)
scaling_font = pygame.font.Font("assets/font/Pixeltype.ttf", 25)
bold_font = pygame.font.Font("assets/font/Pixeltype.ttf", 29)
bold_font.bold = True
small_font = pygame.font.Font("assets/font/Pixeltype.ttf", 15)
#endregion

#region Level assets
SKY_SURF = pygame.image.load("assets/level/sky.png").convert()
sky_pos_1 = 0
sky_pos_2 = 800
GROUND_SURF = pygame.image.load("assets/level/ground.png").convert()
#endregion

#region Player
# SUNFLOWER
sunflower_player_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_walk_1.png").convert_alpha(), 1.2), 
    pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_walk_2.png").convert_alpha(), 1.2)
]
sunflower_player_jump = pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_jump.png").convert_alpha(), 1.2)
sunflower_player_dash_right = pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_dash_right.png").convert_alpha(), 1.2)
sunflower_player_dash_left = pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_dash_left.png").convert_alpha(), 1.2)
sunflower_player_stare = pygame.image.load("assets/player/sunflower/player_stare.png").convert_alpha()

# CARROT
carrot_player_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/player/carrot/player_walk_1.png").convert_alpha(), 1.2), 
    pygame.transform.scale_by(pygame.image.load("assets/player/carrot/player_walk_2.png").convert_alpha(), 1.2)
]
carrot_player_jump = pygame.transform.scale_by(pygame.image.load("assets/player/carrot/player_jump.png").convert_alpha(), 1.2)
carrot_player_dash_right = pygame.transform.scale_by(pygame.image.load("assets/player/carrot/player_dash_right.png").convert_alpha(), 1.2)
carrot_player_dash_left = pygame.transform.scale_by(pygame.image.load("assets/player/carrot/player_dash_left.png").convert_alpha(), 1.2)
carrot_player_stare = pygame.image.load("assets/player/carrot/player_stare.png").convert_alpha()

# BANANA
banana_player_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/player/banana/player_walk_1.png").convert_alpha(), 1.2), 
    pygame.transform.scale_by(pygame.image.load("assets/player/banana/player_walk_2.png").convert_alpha(), 1.2)
]
banana_player_jump = pygame.transform.scale_by(pygame.image.load("assets/player/banana/player_jump.png").convert_alpha(), 1.2)
banana_player_dash_right = pygame.transform.scale_by(pygame.image.load("assets/player/banana/player_dash_right.png").convert_alpha(), 1.2)
banana_player_dash_left = pygame.transform.scale_by(pygame.image.load("assets/player/banana/player_dash_left.png").convert_alpha(), 1.2)
banana_player_stare = pygame.image.load("assets/player/banana/player_stare.png").convert_alpha()

# STRAWBERRY
strawberry_player_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/player/strawberry/player_walk_1.png").convert_alpha(), 1.2), 
    pygame.transform.scale_by(pygame.image.load("assets/player/strawberry/player_walk_2.png").convert_alpha(), 1.2)
]
strawberry_player_jump = pygame.transform.scale_by(pygame.image.load("assets/player/strawberry/player_jump.png").convert_alpha(), 1.2)
strawberry_player_dash_right = pygame.transform.scale_by(pygame.image.load("assets/player/strawberry/player_dash_right.png").convert_alpha(), 1.2)
strawberry_player_dash_left = pygame.transform.scale_by(pygame.image.load("assets/player/strawberry/player_dash_left.png").convert_alpha(), 1.2)
strawberry_player_stare = pygame.image.load("assets/player/strawberry/player_stare.png").convert_alpha()

player_index = 0
player_surf = sunflower_player_walk[player_index]
player_rect = player_surf.get_rect(bottomleft=(25, constants.GROUND_Y))
player_hitbox = pygame.Rect(0, 0, 12, 40)
#endregion

#region Obstacles
zombie_crawler_walk = [
    # https://pixabay.com/illustrations/pixel-zombie-monster-walker-creepy-9643035/ (scaled down and slightly changed)
    pygame.transform.smoothscale_by(pygame.image.load("assets/obstacles/zombie_crawler/crawler_walk_1.png").convert_alpha(), 0.8), 
    pygame.transform.smoothscale_by(pygame.image.load("assets/obstacles/zombie_crawler/crawler_walk_2.png").convert_alpha(), 0.8)
]

zombie_head_walk = [
    # inspired off pvz basic zombie's heads (changed to avoid copyright)
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_head/zombie_head_1.png").convert_alpha(), 2), 
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_head/zombie_head_2.png").convert_alpha(), 2)
]

zombie_charger_walk = [
    # inspired off https://www.reddit.com/r/DeadAhead/comments/17o2fko/some_of_my_oc_include_that_mfcker_charger_zombie/ (middle brute)
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_charger/charger_base.png").convert_alpha(), 1.6),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_charger/charger_run_1.png").convert_alpha(), 1.6),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_charger/charger_run_2.png").convert_alpha(), 1.6)
]

zombie_bomber_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_1_ignited.png"), 1.5),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_1_calm.png"), 1.5),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_2_ignited.png"), 1.5),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_2_calm.png"), 1.5),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_3_ignited.png"), 1.5),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/bomber_3_calm.png"), 1.5),
]
explosion = [
    # https://ansimuz.itch.io/explosion-animations-pack (check bomber folder for license)
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion1.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion2.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion3.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion4.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion5.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion6.png"), 8),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_bomber/explosion7.png"), 8),
]
explosion_frame = -1
explosion_pos = (0, 0)

zombie_imp_walk = [
    # https://pixabay.com/illustrations/zombie-monster-pixel-undead-scary-9647265/
    # https://pixabay.com/illustrations/zombie-monster-undead-pixel-scary-9647266/
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_imp/idle.png"), 1),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_imp/leap.png"), 1)
]

zombie_miner_walk = [
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_miner/burrow.png"), 1.2),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_miner/burrow_warn.png"), 1.2),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_miner/miner_1.png"), 1.2),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_miner/miner_2.png"), 1.2)
]

zombie_shield_walk = [
    # https://ironnbutterfly.itch.io/zombie-sprite (by ironnbutterfly, see comments)
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_1.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_2.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_3.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_4.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_5.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_6.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_7.png"), 3),
    pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_shield/shield_8.png"), 3)
]
#endregion

#region Powerups
last_powerup_spawn = 0
powerup_cooldown = randint(25000, 30000)
#powerup_cooldown = 0
active = "none"

score_booster = pygame.transform.scale_by(pygame.image.load("assets/powerups/score_booster.png"), 3)
invulnerability = pygame.transform.scale_by(pygame.image.load("assets/powerups/invulnerability.png"), 3)
lives_powerup = pygame.transform.scale_by(pygame.image.load("assets/powerups/lives.png"), 3)
heart = pygame.transform.scale_by(pygame.image.load("assets/powerups/heart.png"), 3)
powerup_rect = score_booster.get_rect(midleft = (800, 230))
#endregion

#region Sounds
## https://pixabay.com/service/license-summary/

## https://pixabay.com/sound-effects/pixel-jump-319167/
player_jump_sound = pygame.mixer.Sound("assets/sounds/player_jump.mp3")
player_jump_sound.set_volume(0.15)

## https://pixabay.com/sound-effects/woosh-230554/
player_dash = pygame.mixer.Sound("assets/sounds/player-dash.mp3")
player_dash.set_volume(0.2)

## https://pixabay.com/music/video-games-gaming-music-8-bit-console-play-background-intro-theme-342069/
intro_music = pygame.mixer.Sound("assets/sounds/intro_music.mp3")
intro_music.set_volume(0.5)
## https://pixabay.com/music/video-games-exploration-chiptune-rpg-adventure-theme-336428/
level_main = pygame.mixer.Sound("assets/sounds/level_main.mp3")
level_main.set_volume(0.5)

# https://pixabay.com/sound-effects/balloon-pop-48030/
pop = pygame.mixer.Sound("assets/sounds/balloon-pop.mp3")
pop.set_volume(0.3)

# https://pixabay.com/sound-effects/click-buttons-ui-menu-sounds-effects-button-7-203601/
menu_click = pygame.mixer.Sound('assets/sounds/menu-click.mp3')

# https://pixabay.com/sound-effects/turn-a-page-336933/
page_turn = pygame.mixer.Sound("assets/sounds/page-turn.mp3")
#endregion

#region Game states
zombie_stare = pygame.transform.scale_by(pygame.image.load("assets/obstacles/zombie_crawler/crawler_walk_1.png").convert_alpha(), 2) # the zombie stares. same license as above
player_stare = pygame.transform.grayscale(pygame.transform.scale_by(pygame.image.load("assets/player/sunflower/player_stare.png"), 3))

game_over = pygame.transform.scale_by(game_font.render("Game Over!", False, "Green"), 3) # Game over!
score_text = pygame.transform.scale_by(game_font.render(f"Score: {score // 100}", False, "Green"), 2)

start_screen = pygame.image.load("assets/level/start_screen.png").convert()
start_opacity = 0

# Hardcoded
jump_rect = pygame.Rect(290, 150, 55, 20)
dash_right_rect = pygame.Rect(290, 175, 55, 20)
dash_left_rect = pygame.Rect(290, 200, 55, 20)
pop_balloon_rect = pygame.Rect(290, 225, 55, 20)

dash_freedom_rect = pygame.Rect(290, 150, 55, 20)
score_thresholds_rect = pygame.Rect(290, 170, 55, 20)
lives_rect = pygame.Rect(290, 190, 55, 20)
balloon_destruction_rect = pygame.Rect(290, 210, 55, 20)
music_rect = pygame.Rect(290, 230, 55, 20)
sound_fx_rect = pygame.Rect(395, 230, 55, 20)

# Slightly opaque screen
see_through = pygame.Surface((800, 400)).convert_alpha()
see_through.fill((69, 69, 69, 190))
see_through_rect = see_through.get_rect(topleft=(0, 0))

pause_text = pygame.transform.scale_by(game_font.render("PAUSED", False, "Black"), 3)
#endregion

#region Yellowboss sprites
intro_text = pygame.transform.scale_by(game_font.render("Press SPACE to jump over obstacles!", False, "Black"), 2)
intro_text_rect = intro_text.get_rect(center = (400, 160))

intro_text_2 = pygame.transform.scale_by(game_font.render("Good job!", False, "Black"), 2)
intro_text_2_rect = intro_text_2.get_rect(center = (400, 160))

intro_text_3 = pygame.transform.scale_by(game_font.render("Keep avoiding obstacles to gain score!", False, "Black"), 2)
intro_text_3_rect = intro_text_3.get_rect(center = (400, 180))

# pretend all mentions of zomboss are not here. i dont own rights to the name
zomboss_sprite = {
    "anger": pygame.transform.scale_by(pygame.image.load("assets/zomboss/anger.png").convert_alpha(), 3.25),
    "confusion": pygame.transform.scale_by(pygame.image.load("assets/zomboss/confusion.png").convert_alpha(), 3.25),
    "happiness": pygame.transform.scale_by(pygame.image.load("assets/zomboss/happiness.png").convert_alpha(), 3.25),
    "idle": pygame.transform.scale_by(pygame.image.load("assets/zomboss/idle.png").convert_alpha(), 3.25),
    "sadness": pygame.transform.scale_by(pygame.image.load("assets/zomboss/sadness.png").convert_alpha(), 3.25),
    "terror": pygame.transform.scale_by(pygame.image.load("assets/zomboss/terror.png").convert_alpha(), 3.25)
}
text_box = pygame.transform.scale(pygame.image.load("assets/zomboss/chat_bubble.png").convert_alpha(), (550, 90))
zomboss_title = pygame.transform.scale_by(bold_font.render("Doctor Gregory Yellowboss", False, "Red"), 1)
typerwriter_1 = pygame.transform.scale_by(scaling_font.render("", False, "Black"), 1)
typerwriter_2 = pygame.transform.scale_by(scaling_font.render("", False, "Black"), 1)
typerwriter_3 = pygame.transform.scale_by(scaling_font.render("", False, "Black"), 1)
continue_text = pygame.transform.scale_by(small_font.render("Press RETURN to continue...", False, "black"), 1)
zomboss_audio = [
    # https://pixabay.com/sound-effects/curious-zombies-moan-medium-340258/
    pygame.mixer.Sound("assets/sounds/zomboss/1.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/2.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/3.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/4.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/5.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/6.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/7.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/8.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/9.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/10.mp3"),
    pygame.mixer.Sound("assets/sounds/zomboss/11.mp3")
]
for i in zomboss_audio: i.set_volume(0.7)
#endregion

#region Timers
timer_list = ["next_obstacle_spawn", "zombie_head", "zombie_crawler", "zombie_charger", "zombie_bomber", "explosion", "zombie_imp", "zombie_miner", "zombie_shield"]
timers = {
    "next_obstacle_spawn": pygame.time.get_ticks() + constants.OBSTACLE_SPAWN_TIME,
    "zombie_head": pygame.time.get_ticks() + 100,
    "zombie_crawler": pygame.time.get_ticks() + 100,
    "zombie_charger": pygame.time.get_ticks() + 100,
    "zombie_bomber": pygame.time.get_ticks() + 100,
    "explosion": pygame.time.get_ticks() + 100,
    "zombie_imp": pygame.time.get_ticks() + 100,
    "zombie_miner": pygame.time.get_ticks() + 100,
    "zombie_shield": pygame.time.get_ticks() + 100
}

zomboss_typewriter = pygame.USEREVENT + 4
pygame.time.set_timer(zomboss_typewriter, 0)
#endregion

#region Debug stuff
coords_text = game_font.render("0, 0", False, "Black")
timer_text = game_font.render("0", False, "Black")
paused_text = game_font.render("False", False, "Black")
game_ticks_text = game_font.render("0", False, "Black")
#endregion