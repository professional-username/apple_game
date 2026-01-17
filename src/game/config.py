"""
Game configuration constants.
"""

import os

# Asset paths
ASSETS_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'assets')
PLAYER_IMAGE_PATH = os.path.join(ASSETS_DIR, 'hedgehog.png')
APPLE_IMAGE_PATH = os.path.join(ASSETS_DIR, 'apple.png')
OBSTACLE_IMAGE_PATH = os.path.join(ASSETS_DIR, 'fox.png')

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (RGB)
BACKGROUND_COLOR = (30, 30, 40)
TEXT_COLOR = (240, 240, 240)

# Game settings
INITIAL_LIVES = 3
APPLES_TO_WIN = 10
OBSTACLE_SPEED_INCREASE_PER_APPLE = 0.2

# Player physics
PLAYER_MAX_SPEED = 8
PLAYER_ACCELERATION = 0.5
PLAYER_FRICTION = 0.92
# Player size will be determined by sprite dimensions
PLAYER_SCALE = 0.5  # Scale factor for player sprite
PLAYER_RADIUS = 25  # Approximate collision radius for player

# Apple settings
APPLE_SCALE = 0.4
APPLE_RADIUS = 20   # Approximate collision radius for apple
APPLE_SPAWN_INTERVAL = 2000  # milliseconds
MAX_APPLES = 5

# Obstacle settings
OBSTACLE_SCALE = 0.5
OBSTACLE_RADIUS = 30  # Approximate collision radius for obstacle
OBSTACLE_COUNT = 5
OBSTACLE_MIN_SPEED = 0.5
OBSTACLE_MAX_SPEED = 2.0
OBSTACLE_BOUNCE = True

# Font
FONT_SIZE = 24
