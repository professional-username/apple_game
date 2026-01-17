"""
Game configuration constants.
"""

import os

# Asset paths
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets")
PLAYER_IMAGE_PATH = os.path.join(ASSETS_DIR, "hedgehog.png")
APPLE_IMAGE_PATH = os.path.join(ASSETS_DIR, "apple.png")
OBSTACLE_IMAGE_PATH = os.path.join(ASSETS_DIR, "fox.png")
GRASS_IMAGE_PATH = os.path.join(ASSETS_DIR, "grass.png")

# Sprite scaling (original sprites are 16x16)
SPRITE_BASE_SIZE = 48
SPRITE_SCALE_FACTOR = 1.0  # Scale up pixel art (16 * 3 = 48)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (RGB)
BACKGROUND_COLOR = (92, 153, 33)
TEXT_COLOR = (240, 240, 240)

# Game settings
INITIAL_LIVES = 3
APPLES_TO_WIN = 15
OBSTACLE_SPEED_INCREASE_PER_APPLE = 0.2

# Player physics
PLAYER_MAX_SPEED = 8
PLAYER_ACCELERATION = 0.5
PLAYER_FRICTION = 0.92
# Player size will be determined by sprite dimensions
PLAYER_SCALE = SPRITE_SCALE_FACTOR  # Scale factor for player sprite
PLAYER_RADIUS = int(
    SPRITE_BASE_SIZE * SPRITE_SCALE_FACTOR * 0.5
)  # Approximate collision radius for player

# Apple settings
APPLE_SCALE = SPRITE_SCALE_FACTOR
APPLE_RADIUS = int(
    SPRITE_BASE_SIZE * SPRITE_SCALE_FACTOR * 0.5
)  # Approximate collision radius for apple
APPLE_SPAWN_INTERVAL = 2000  # milliseconds
MAX_APPLES = 5

# Obstacle settings
OBSTACLE_SCALE = SPRITE_SCALE_FACTOR
OBSTACLE_RADIUS = int(
    SPRITE_BASE_SIZE * SPRITE_SCALE_FACTOR * 0.5
)  # Approximate collision radius for obstacle
OBSTACLE_COUNT = 5
OBSTACLE_MIN_SPEED = 0.5
OBSTACLE_MAX_SPEED = 2.0
OBSTACLE_BOUNCE = True
OBSTACLE_ATTRACTION_RANGE = (
    200  # Pixels within which obstacles accelerate towards player
)
OBSTACLE_ATTRACTION_FORCE = 0.05  # Acceleration per frame when in range
OBSTACLE_DECELERATION = (
    0.02  # Rate at which velocity returns to base when not attracted
)

# Boid behavior settings
BOID_PERCEPTION_RANGE = 150.0  # How far an obstacle can see other obstacles
BOID_SEPARATION_RANGE = 50.0  # Distance at which separation force becomes strong
BOID_SEPARATION_FORCE = 0.1  # Strength of separation steering
BOID_ALIGNMENT_FORCE = 0.05  # Strength of alignment steering
BOID_COHESION_FORCE = 0.03  # Strength of cohesion steering

# Font
FONT_SIZE = 24
