"""
Main entry point for the game.
"""

import pygame
import sys
import time
import os
from game.behavior import create_initial_state, update_game_state
from game.rendering import render_all
from game import config


def load_sounds():
    """Load all sound effects. Returns empty dict if mixer fails."""
    sounds = {}
    assets_dir = os.path.join(os.path.dirname(__file__), "..", "assets")

    sound_files = {
        "eat": "eating-sound-effect.mp3",
        "ouch": "ouch-sound-effect.mp3",
        "victory": "victory.mp3",
        "game_over": "game-over.mp3",
    }

    # Try to initialize mixer, fall back silently if unavailable
    try:
        pygame.mixer.init()
        mixer_available = pygame.mixer.get_init() is not None
    except (NotImplementedError, pygame.error):
        mixer_available = False

    if not mixer_available:
        print("Warning: pygame.mixer not available. Sound effects disabled.")
        return sounds

    for key, filename in sound_files.items():
        path = os.path.join(assets_dir, filename)
        if os.path.exists(path):
            try:
                sounds[key] = pygame.mixer.Sound(path)
            except pygame.error as e:
                print(f"Warning: Could not load sound {filename}: {e}")
                sounds[key] = None
        else:
            print(f"Warning: Sound file not found: {path}")
            sounds[key] = None

    return sounds


def main():
    """Main game loop."""
    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Apple Chaser")
    clock = pygame.time.Clock()

    # Initialize font
    font = pygame.font.SysFont(None, config.FONT_SIZE)

    # Load sounds
    sounds = load_sounds()

    # Create initial game state
    state = create_initial_state()

    # Track previous state to detect changes
    prev_apples_collected = state.player.apples_collected
    prev_lives = state.player.lives
    prev_game_over = state.game_over
    prev_game_won = state.game_won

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
                    prev_apples_collected = state.player.apples_collected
                    prev_lives = state.player.lives
                    prev_game_over = state.game_over
                    prev_game_won = state.game_won
                elif event.key == pygame.K_ESCAPE:
                    running = False

        # Update game state
        update_game_state(state, mouse_x, mouse_y, current_time, sounds)

        # Check for state changes to play sounds
        if state.player.apples_collected > prev_apples_collected:
            if sounds.get("eat"):
                sounds["eat"].play()
            prev_apples_collected = state.player.apples_collected

        if state.player.lives < prev_lives:
            if sounds.get("ouch"):
                sounds["ouch"].play()
            prev_lives = state.player.lives

        if state.game_over and not prev_game_over:
            if sounds.get("game_over"):
                sounds["game_over"].play()
            prev_game_over = state.game_over

        if state.game_won and not prev_game_won:
            if sounds.get("victory"):
                sounds["victory"].play()
            prev_game_won = state.game_won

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
