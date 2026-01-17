"""
Main entry point for the game.
"""

import pygame
import sys
import time
from game.behavior import create_initial_state, update_game_state
from game.rendering import render_all
from game import config


def main():
    """Main game loop."""
    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Apple Chaser")
    clock = pygame.time.Clock()
    
    # Initialize font
    font = pygame.font.SysFont(None, config.FONT_SIZE)
    
    # Create initial game state
    state = create_initial_state()
    
    # Main game loop
    running = True
    while running:
        # Get mouse position
        mouse_x, mouse_y = pygame.mouse.get_pos()
        current_time = time.time() * 1000  # Current time in milliseconds
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and (state.game_over or state.game_won):
                    # Restart game
                    state = create_initial_state()
                elif event.key == pygame.K_ESCAPE:
                    running = False
        
        # Update game state
        update_game_state(state, mouse_x, mouse_y, current_time)
        
        # Render everything
        render_all(screen, font, state, mouse_x, mouse_y)
        
        # Update display
        pygame.display.flip()
        
        # Cap at 60 FPS
        clock.tick(60)
    
    # Clean up
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
