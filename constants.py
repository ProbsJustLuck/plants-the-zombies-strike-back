# A constants file, variables used globally that do not change.

import pygame

GROUND_Y = 300  # The Y-coordinate of the ground level
JUMP_GRAVITY_START_SPEED = -20  # The speed at which the player jumps
MUSIC_FADE_TIME = 250 # The speed of which music fades out (in MS)
OBSTACLE_SPAWN_TIME = 3200 # The delay of the first obstacle spawning
STAGE_THRESHOLDS = [210, 360, 650, 800, 1200, 1500, 1700]  # The score thresholds for each stage
#STAGE_THRESHOLDS = [1200] # debugging stuff
EXPLOSION_TICKS_PER_FRAME = 60 # How many frames to change the explosion by 1 frame 

DEFAULT_JUMP_KEY = pygame.K_SPACE
DEFAULT_DASH_RIGHT_KEY = pygame.K_d
DEFAULT_DASH_LEFT_KEY = pygame.K_a
DEFAULT_BALLOON_POP_KEY = pygame.K_c

TYPEWRITER_SPEED = 3 # The speed at which the zomboss typewriter types
TYPEWRITER_LINE_1_HEIGHT = 350
TYPEWRITER_LINE_2_HEIGHT = 365
TYPEWRITER_LINE_3_HEIGHT = 380