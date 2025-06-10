# Used to handle global variables. These can change, unlike constants. Couldn't use globals.py (because globals is apparantly is a function ??)
import pygame
import constants

start_time = 0 # The time in ticks in which the current game session started
pause_time = 0 # The total time in ticks in which the game was paused, reset each session
pause_time_add = 0
pause_time_old = 0
paused = False
dialogue_time = 0 # The total time in ticks in which the game was in dialogue, reset each session
dialogue_time_add = 0
dialogue_time_old = 0
boosting_score_total = 0
boosting_score_add = 0
boosting_score_old = 0
dialogue = False
skip_reset = False

controls_menu = False
keys = {
    "jump": constants.DEFAULT_JUMP_KEY,
    "dash_right": constants.DEFAULT_DASH_RIGHT_KEY,
    "dash_left": constants.DEFAULT_DASH_LEFT_KEY,
    "pop_balloon": constants.DEFAULT_BALLOON_POP_KEY
}
controls_back_rect = None

waiting_for_key = [False, "None"]

current_stage = 0  # Start at stage 0
max_stage = len(constants.STAGE_THRESHOLDS) # The max stages in the game

render_screen = True # Handle rending start/end screens
score = 0 # Game score
is_playing = False  # Whether in game or in menu
players_gravity_speed = 0  # The current speed at which the player falls
dashing = [False, 0, "None"]
obstacle_rect_list = [] # List of obstacles
running = True # Pygame main loop, kills pygame when False

invulnerable = False
invulnerability_frames = 0
boosting_score = False
boosting_score_frames = 0
tmp_invul = False
tmp_invul_frames = 0


tw_queries = [] # A list of queries for the typewriter to display
tw_counter = 0 # Private variable for the typewriter, represents how many characters should be displayed
tw_active_message = 0 # The current typewriter message to show in the query
tw_skipped = False # Whether or not the user skipped the current dialogue.
tw_waiting = False # Whether or not the user is being timed on "continue" showing up
tw_continue = False # Whether or not the user is currently seeing "continue" on TW dialogue
tw_done = False # Whether or not the typewriter is finished with it's current query

controls_sect = "Controls"
options_controls_rect = None
options_difficulty_rect = None
options_skins_rect = None

# Difficulty controls
dash_freedom = "limited"
score_thresholds = "normal"
starting_lives = 1
lives = 1
balloon_destruction = "click"

# Skin control
current_skin = "sunflower"
sunflower_rect = None
carrot_rect = None
banana_rect = None
strawberry_rect = None

start_game_rect = None
controls_rect = None
quit_rect = None

pause_quit_rect = None
pause_resume_rect = None