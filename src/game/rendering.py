"""
Functions for rendering game elements.
"""

import pygame
import os
import math
import random
from . import config

# Global cache for loaded and scaled images
_image_cache = {}

# Grass background data
_grass_tiles = None

def _load_image(path, scale=1.0):
    """Load and scale an image, caching the result."""
    cache_key = (path, scale)
    if cache_key in _image_cache:
        return _image_cache[cache_key]
    
    if not os.path.exists(path):
        # Fallback to a colored circle if image not found
        _image_cache[cache_key] = None
        return None
    
    image = pygame.image.load(path).convert_alpha()
    if scale != 1.0:
        orig_width, orig_height = image.get_size()
        new_size = (int(orig_width * scale), int(orig_height * scale))
        image = pygame.transform.smoothscale(image, new_size)
    
    _image_cache[cache_key] = image
    return image

def _init_grass_tiles():
    """Initialize grass tile positions and rotations."""
    global _grass_tiles
    if _grass_tiles is not None:
        return
    
    # Load grass image
    grass_image = _load_image(config.GRASS_IMAGE_PATH, config.SPRITE_SCALE_FACTOR)
    if grass_image is None:
        _grass_tiles = []
        return
    
    # Get tile dimensions
    tile_width = grass_image.get_width()
    tile_height = grass_image.get_height()
    
    # When rotating, the image may extend beyond its original size
    # The maximum dimension after rotation is the diagonal of the original tile
    max_dim = int(math.sqrt(tile_width**2 + tile_height**2))
    
    # Calculate number of tiles needed to cover the screen with overlap
    # Use max_dim to ensure no gaps
    num_x = config.SCREEN_WIDTH // max_dim + 3
    num_y = config.SCREEN_HEIGHT // max_dim + 3
    
    # Generate tiles with random rotations
    _grass_tiles = []
    for i in range(num_x):
        for j in range(num_y):
            # Position tiles with some overlap
            x = i * max_dim - max_dim // 2
            y = j * max_dim - max_dim // 2
            # Random angle in degrees
            angle = random.uniform(0, 360)
            # Store tile data: (image, x, y, angle)
            _grass_tiles.append((grass_image, x, y, angle))

def _get_player_image(angle):
    """Get the player image rotated to face the given angle (in radians)."""
    # Load base image
    base_image = _load_image(config.PLAYER_IMAGE_PATH, config.PLAYER_SCALE)
    if base_image is None:
        return None
    
    # Convert angle from radians to degrees
    degrees = math.degrees(angle)
    # The angle points from player to mouse
    # We want the sprite to face towards the mouse, which means its "up" should point in that direction
    # The sprite's natural "up" is at -90 degrees in pygame's coordinate system
    # So we need to rotate the sprite by (angle - (-90)) = angle + 90
    degrees = degrees + 90
    # Rotate the image (negative because pygame rotates clockwise)
    rotated = pygame.transform.rotate(base_image, -degrees)
    return rotated

def draw_grass_background(screen):
    """Draw tiled grass background with random rotations."""
    global _grass_tiles
    if _grass_tiles is None:
        _init_grass_tiles()
    
    if not _grass_tiles:
        # Fallback to solid color if grass image not found
        screen.fill(config.BACKGROUND_COLOR)
        return
    
    for grass_image, x, y, angle in _grass_tiles:
        # Rotate the grass tile
        rotated = pygame.transform.rotate(grass_image, angle)
        # Get the rect to center the rotated image at (x, y)
        rect = rotated.get_rect(center=(x + grass_image.get_width() // 2, 
                                         y + grass_image.get_height() // 2))
        screen.blit(rotated, rect)

def draw_player(screen, player, mouse_x, mouse_y):
    """Draw the player character facing the mouse."""
    # Calculate angle to mouse
    dx = mouse_x - player.x
    dy = mouse_y - player.y
    angle = math.atan2(dy, dx)  # Result in radians
    
    # Get rotated player image
    player_image = _get_player_image(angle)
    
    if player_image is None:
        # Fallback to a circle
        pygame.draw.circle(
            screen,
            (100, 200, 255),
            (int(player.x), int(player.y)),
            config.PLAYER_RADIUS
        )
    else:
        # Get the rect centered at player position
        rect = player_image.get_rect(center=(int(player.x), int(player.y)))
        screen.blit(player_image, rect)

def draw_apple(screen, apple):
    """Draw an apple sprite."""
    apple_image = _load_image(config.APPLE_IMAGE_PATH, config.APPLE_SCALE)
    if apple_image is None:
        # Fallback to a circle
        pygame.draw.circle(
            screen,
            (255, 80, 80),
            (int(apple.x), int(apple.y)),
            config.APPLE_RADIUS
        )
    else:
        rect = apple_image.get_rect(center=(int(apple.x), int(apple.y)))
        screen.blit(apple_image, rect)

def draw_obstacle(screen, obstacle):
    """Draw an obstacle sprite."""
    obstacle_image = _load_image(config.OBSTACLE_IMAGE_PATH, config.OBSTACLE_SCALE)
    if obstacle_image is None:
        # Fallback to a circle
        pygame.draw.circle(
            screen,
            (255, 255, 100),
            (int(obstacle.x), int(obstacle.y)),
            config.OBSTACLE_RADIUS
        )
    else:
        rect = obstacle_image.get_rect(center=(int(obstacle.x), int(obstacle.y)))
        screen.blit(obstacle_image, rect)

def draw_ui(screen, font, player):
    """Draw the game UI (score, lives)."""
    # Score
    score_text = font.render(f"Apples: {player.apples_collected}/{config.APPLES_TO_WIN}", True, config.TEXT_COLOR)
    screen.blit(score_text, (10, 10))
    
    # Lives
    lives_text = font.render(f"Lives: {player.lives}", True, config.TEXT_COLOR)
    screen.blit(lives_text, (10, 40))


def draw_game_over(screen, font, game_won):
    """Draw game over/win screen."""
    if game_won:
        text = font.render("YOU WIN! Press R to restart", True, config.TEXT_COLOR)
    else:
        text = font.render("GAME OVER! Press R to restart", True, config.TEXT_COLOR)
    
    text_rect = text.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2))
    screen.blit(text, text_rect)


def render_all(screen, font, state, mouse_x, mouse_y):
    """Render all game elements."""
    # Draw grass background
    draw_grass_background(screen)
    
    # Draw game elements
    for apple in state.apples:
        draw_apple(screen, apple)
    
    for obstacle in state.obstacles:
        draw_obstacle(screen, obstacle)
    
    draw_player(screen, state.player, mouse_x, mouse_y)
    
    # Draw UI
    draw_ui(screen, font, state.player)
    
    # Draw game over if needed
    if state.game_over or state.game_won:
        draw_game_over(screen, font, state.game_won)
