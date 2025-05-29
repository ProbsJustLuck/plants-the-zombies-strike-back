import pygame
import constants

screen = pygame.display.set_mode((800, 400))

pygame.mixer.init()
pygame.font.init()
game_font = pygame.font.Font("assets/font/Pixeltype.ttf", 50)

SKY_SURF = pygame.image.load("assets/level/sky.png").convert()
GROUND_SURF = pygame.image.load("assets/level/ground.png").convert()

# Load sprite assets
player_walk = [pygame.transform.scale_by(pygame.image.load("assets/player/player_walk_1.png").convert_alpha(), 1.2), pygame.transform.scale_by(pygame.image.load("assets/player/player_walk_2.png").convert_alpha(), 1.2)]
player_index = 0
player_jump = pygame.transform.scale_by(pygame.image.load("assets/player/player_jump.png").convert_alpha(), 1.2)

player_surf = player_walk[player_index]
player_rect = player_surf.get_rect(bottomleft=(25, constants.GROUND_Y))

# Handle obstacles
egg_walk = [pygame.image.load("assets/egg/egg_1.png").convert_alpha(), pygame.image.load("assets/egg/egg_2.png").convert_alpha()]
egg_index = 0
egg_surf = egg_walk[egg_index]

zombie_head_walk = [pygame.transform.scale_by(pygame.image.load("assets/zombie_head/zombie_head_1.png").convert_alpha(), 2), pygame.transform.scale_by(pygame.image.load("assets/zombie_head/zombie_head_2.png").convert_alpha(), 2)]
zombie_head_index = 0
zombie_head_surf = zombie_head_walk[zombie_head_index]

obstacle_rect_list = []

# Sounds
player_jump_sound = pygame.mixer.Sound("assets/sounds/player_jump.mp3")

intro_music = pygame.mixer.Sound("assets/sounds/intro_music.mp3")
level_main = pygame.mixer.Sound("assets/sounds/level_main.mp3")

# Load end screen
player_stare = pygame.transform.scale2x(pygame.image.load("assets/player/player_stare.png").convert_alpha())
player_stare_rect = player_stare.get_rect(center = (400, 200))

game_name = pygame.transform.scale_by(game_font.render("Plants: the zombies strike back", False, "Green"), 1.5)
game_name_rect = game_name.get_rect(center = (400, 80))