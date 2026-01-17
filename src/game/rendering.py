"""
Functions for rendering game elements.
"""

import pygame
from . import config


def draw_player(screen, player):
    """Draw the player character."""
    pygame.draw.circle(
        screen,
        config.PLAYER_COLOR,
        (int(player.x), int(player.y)),
        config.PLAYER_RADIUS
    )


def draw_apple(screen, apple):
    """Draw an apple."""
    pygame.draw.circle(
        screen,
        config.APPLE_COLOR,
        (int(apple.x), int(apple.y)),
        config.APPLE_RADIUS
    )


def draw_obstacle(screen, obstacle):
    """Draw an obstacle."""
    pygame.draw.circle(
        screen,
        config.OBSTACLE_COLOR,
        (int(obstacle.x), int(obstacle.y)),
        config.OBSTACLE_RADIUS
    )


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


def render_all(screen, font, state):
    """Render all game elements."""
    # Clear screen
    screen.fill(config.BACKGROUND_COLOR)
    
    # Draw game elements
    for apple in state.apples:
        draw_apple(screen, apple)
    
    for obstacle in state.obstacles:
        draw_obstacle(screen, obstacle)
    
    draw_player(screen, state.player)
    
    # Draw UI
    draw_ui(screen, font, state.player)
    
    # Draw game over if needed
    if state.game_over or state.game_won:
        draw_game_over(screen, font, state.game_won)
