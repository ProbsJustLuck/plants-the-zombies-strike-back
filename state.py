# Used to handle global variables. These can change, unlike constants. Couldn't use globals.py (because globals is apparantly is a function ??)

import constants

start_time = 0 # The time in ticks in which the current game session started
pause_time = 0 # The total time in ticks in which the game was paused, reset each session
pause_time_add = 0
pause_time_old = 0
paused = False # Whether the game is paused or not
dialogue_time = 0 # The total time in ticks in which the game was in dialogue, reset each session
dialogue_time_add = 0
dialogue_time_old = 0
boosting_score_total = 0 # The total time spent under the boosting powerup
boosting_score_add = 0
boosting_score_old = 0
dialogue = False # Whether the game is in dialogue or not
skip_reset = False # Whether to skip a reset of the timers (an internal variable used for score)
last_killed_by = "" # The last enemy the player was killed by

controls_menu = False # Whether the game is in the options menu or not
keys = { # A dict containing all the customizable key bindings
    "jump": constants.DEFAULT_JUMP_KEY,
    "dash_right": constants.DEFAULT_DASH_RIGHT_KEY,
    "dash_left": constants.DEFAULT_DASH_LEFT_KEY,
    "pop_balloon": constants.DEFAULT_BALLOON_POP_KEY
}
controls_back_rect = None # Internally used to detect when we go back to the main menu
infopedia_menu = False # Whether the game is in the infopedia menu or not.

waiting_for_key = [False, "None"] # Internally used to detect when we're waiting for a key to pressed for a keybind

current_stage = 0  # Start at stage 0
max_stage = len(constants.STAGE_THRESHOLDS) # The max number of stages in the game

render_screen = True # Handle rendering start/end screens (we render them once to avoid lag)
score = 0 # Game score
is_playing = False  # Whether we're playing the or in the main/end menu
players_gravity_speed = 0  # The current speed at which the player falls
dashing = [False, 0, "None"] # Used to detect when we're dashing and in what direction
obstacle_rect_list = [] # List of obstacles
running = True # Pygame main loop, kills pygame when False 
debug_mode = False # If we're in debug mode (press slash, used for debugging)

invulnerable = False # Whether we're invulnerable by damage
invulnerability_frames = 0 # The start time of when we were invulnerable, so we can disable it accordingly
boosting_score = False # Whether we're boosting score
boosting_score_frames = 0 # Start time of when we boosting score
tmp_invul = False # Whether we're invulnerable by powerup
tmp_invul_frames = 0 # Start time of temp invulerability
hurt_fx = False # Whether we should display a red tint (when we take damage)

main_pause_button = None # Internally used for pausing the game in the top left

# Internally used for typewriter functions
tw_queries = [] # A list of queries for the typewriter to display
tw_counter = 0 # Private variable for the typewriter, represents how many characters should be displayed
tw_active_message = 0 # The current typewriter message to show in the query
tw_skipped = False # Whether or not the user skipped the current dialogue.
tw_waiting = False # Whether or not the user is being timed on "continue" showing up
tw_continue = False # Whether or not the user is currently seeing "continue" on TW dialogue
tw_done = False # Whether or not the typewriter is finished with it's current query

# Internally used for the options menu
controls_sect = "Controls" # What section of the options menu we're in
options_controls_rect = None
options_difficulty_rect = None
options_skins_rect = None

# Difficulty controls
dash_freedom = "limited" # Limited means we can stick to 3 "lanes" when dashing. Free means we can move whereever we want, like we're moving the character normally
score_thresholds = "normal" # Normal means a higher threshold, easy means a quicker ramp up in difficulty
starting_lives = 1 # The starting lives of the game
lives = 1 # The current number of lives the player has
balloon_destruction = "click" # Click means the player should click the bomber to pop it, key means the player should press a key to pop it
music = True # Whether we should play background music
sound_fx = True # whether we should play sounds fxs

# Skin control
current_skin = "sunflower" # The current skin of the player
sunflower_rect = None # All rects below are used internally to detect when the player clicked them
carrot_rect = None
banana_rect = None
strawberry_rect = None

start_game_rect = None
controls_rect = None
infopedia_rect = None
quit_rect = None

# Infopedia
viewing_enemy = "crawler" # The current enemy we're viewing in the infopedia
crawler_rect = None
head_rect = None
charger_rect = None
bomber_rect = None
imp_rect = None
miner_rect = None
shield_rect = None

pause_quit_rect = None
pause_resume_rect = None