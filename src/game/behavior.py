"""
Functions implementing game behavior and logic.
"""

import random
import time
import math
from . import config
from .entities import Player, Apple, Obstacle, GameState


def create_initial_state():
    """Initialize a new game state."""
    state = GameState()
    
    # Create player at center
    state.player = Player(
        x=config.SCREEN_WIDTH // 2,
        y=config.SCREEN_HEIGHT // 2
    )
    state.player.lives = config.INITIAL_LIVES
    
    # Create initial apples
    for _ in range(3):
        spawn_apple(state)
    
    # Create obstacles
    for _ in range(config.OBSTACLE_COUNT):
        spawn_obstacle(state)
    
    state.last_apple_spawn = time.time() * 1000  # Current time in ms
    return state


def spawn_apple(state):
    """Add a new apple at a random position."""
    x = random.randint(config.APPLE_RADIUS, config.SCREEN_WIDTH - config.APPLE_RADIUS)
    y = random.randint(config.APPLE_RADIUS, config.SCREEN_HEIGHT - config.APPLE_RADIUS)
    state.apples.append(Apple(x, y))


def spawn_obstacle(state):
    """Add a new obstacle with random position and velocity."""
    x = random.randint(config.OBSTACLE_RADIUS, config.SCREEN_WIDTH - config.OBSTACLE_RADIUS)
    y = random.randint(config.OBSTACLE_RADIUS, config.SCREEN_HEIGHT - config.OBSTACLE_RADIUS)
    
    # Random direction and speed
    angle = random.uniform(0, 2 * math.pi)
    speed = random.uniform(config.OBSTACLE_MIN_SPEED, config.OBSTACLE_MAX_SPEED)
    vx = math.cos(angle) * speed
    vy = math.sin(angle) * speed
    
    state.obstacles.append(Obstacle(x, y, vx, vy))


def update_player(state, mouse_x, mouse_y):
    """Update player position based on mouse input."""
    player = state.player
    
    # Calculate direction to mouse
    dx = mouse_x - player.x
    dy = mouse_y - player.y
    dist = math.sqrt(dx*dx + dy*dy)
    
    if dist > 0:
        # Normalize and apply acceleration
        dx /= dist
        dy /= dist
        player.vx += dx * config.PLAYER_ACCELERATION
        player.vy += dy * config.PLAYER_ACCELERATION
    
    # Apply friction
    player.vx *= config.PLAYER_FRICTION
    player.vy *= config.PLAYER_FRICTION
    
    # Limit speed
    speed = math.sqrt(player.vx*player.vx + player.vy*player.vy)
    if speed > config.PLAYER_MAX_SPEED:
        player.vx = (player.vx / speed) * config.PLAYER_MAX_SPEED
        player.vy = (player.vy / speed) * config.PLAYER_MAX_SPEED
    
    # Update position
    player.x += player.vx
    player.y += player.vy
    
    # Keep player on screen
    player.x = max(config.PLAYER_RADIUS, min(config.SCREEN_WIDTH - config.PLAYER_RADIUS, player.x))
    player.y = max(config.PLAYER_RADIUS, min(config.SCREEN_HEIGHT - config.PLAYER_RADIUS, player.y))


def update_obstacles(state):
    """Update obstacle positions with boid-like behavior."""
    speed_multiplier = 1.0 + (state.player.apples_collected * config.OBSTACLE_SPEED_INCREASE_PER_APPLE)
    player = state.player
    
    for i, obstacle in enumerate(state.obstacles):
        # Initialize boid forces
        separation_x = 0.0
        separation_y = 0.0
        alignment_x = 0.0
        alignment_y = 0.0
        cohesion_x = 0.0
        cohesion_y = 0.0
        
        nearby_count = 0
        
        # Find nearby obstacles for boid behavior
        for j, other in enumerate(state.obstacles):
            if i == j:
                continue
                
            dx = other.x - obstacle.x
            dy = other.y - obstacle.y
            distance = math.sqrt(dx*dx + dy*dy)
            
            if distance < config.BOID_PERCEPTION_RANGE:
                nearby_count += 1
                
                # Separation: move away if too close
                if distance < config.BOID_SEPARATION_RANGE and distance > 0:
                    # The closer, the stronger the repulsion
                    force = config.BOID_SEPARATION_FORCE * (1.0 - distance / config.BOID_SEPARATION_RANGE)
                    separation_x -= (dx / distance) * force
                    separation_y -= (dy / distance) * force
                
                # Alignment: match velocity of nearby obstacles
                alignment_x += other.vx
                alignment_y += other.vy
                
                # Cohesion: move towards average position
                cohesion_x += other.x
                cohesion_y += other.y
        
        # Apply alignment if there are nearby obstacles
        if nearby_count > 0:
            # Normalize alignment to average
            alignment_x /= nearby_count
            alignment_y /= nearby_count
            # Calculate alignment force (difference from current velocity)
            align_diff_x = alignment_x - obstacle.vx
            align_diff_y = alignment_y - obstacle.vy
            # Apply alignment force
            obstacle.vx += align_diff_x * config.BOID_ALIGNMENT_FORCE
            obstacle.vy += align_diff_y * config.BOID_ALIGNMENT_FORCE
            
            # Apply cohesion
            cohesion_x /= nearby_count
            cohesion_y /= nearby_count
            # Direction towards average position
            coh_dx = cohesion_x - obstacle.x
            coh_dy = cohesion_y - obstacle.y
            coh_dist = math.sqrt(coh_dx*coh_dx + coh_dy*coh_dy)
            if coh_dist > 0:
                obstacle.vx += (coh_dx / coh_dist) * config.BOID_COHESION_FORCE
                obstacle.vy += (coh_dy / coh_dist) * config.BOID_COHESION_FORCE
        
        # Apply separation force (always calculated, even if no nearby_count)
        obstacle.vx += separation_x
        obstacle.vy += separation_y
        
        # Player attraction (overrides boid behavior when in range)
        dx_player = player.x - obstacle.x
        dy_player = player.y - obstacle.y
        distance_to_player = math.sqrt(dx_player*dx_player + dy_player*dy_player)
        
        if distance_to_player < config.OBSTACLE_ATTRACTION_RANGE and distance_to_player > 0:
            # Normalize direction to player
            dx_player /= distance_to_player
            dy_player /= distance_to_player
            # Apply attraction force (stronger than boid forces)
            obstacle.vx += dx_player * config.OBSTACLE_ATTRACTION_FORCE
            obstacle.vy += dy_player * config.OBSTACLE_ATTRACTION_FORCE
        else:
            # When outside attraction range, decelerate towards base velocity
            current_speed = math.sqrt(obstacle.vx**2 + obstacle.vy**2)
            base_speed = math.sqrt(obstacle.base_vx**2 + obstacle.base_vy**2)
            
            if current_speed > base_speed:
                # Decelerate proportionally
                decel_factor = 1.0 - config.OBSTACLE_DECELERATION
                obstacle.vx *= decel_factor
                obstacle.vy *= decel_factor
                
                # Ensure we don't decelerate below base speed
                new_speed = math.sqrt(obstacle.vx**2 + obstacle.vy**2)
                if new_speed < base_speed:
                    if new_speed > 0:
                        obstacle.vx = (obstacle.vx / new_speed) * base_speed
                        obstacle.vy = (obstacle.vy / new_speed) * base_speed
                    else:
                        obstacle.vx = obstacle.base_vx
                        obstacle.vy = obstacle.base_vy
            else:
                # If current speed is at or below base speed, maintain base velocity
                obstacle.vx = obstacle.base_vx
                obstacle.vy = obstacle.base_vy
        
        # Update position with speed multiplier
        obstacle.x += obstacle.vx * speed_multiplier
        obstacle.y += obstacle.vy * speed_multiplier
        
        # Bounce off walls
        if config.OBSTACLE_BOUNCE:
            if obstacle.x <= config.OBSTACLE_RADIUS or obstacle.x >= config.SCREEN_WIDTH - config.OBSTACLE_RADIUS:
                obstacle.vx *= -1
                obstacle.base_vx *= -1  # Also reverse base velocity for consistency
            if obstacle.y <= config.OBSTACLE_RADIUS or obstacle.y >= config.SCREEN_HEIGHT - config.OBSTACLE_RADIUS:
                obstacle.vy *= -1
                obstacle.base_vy *= -1
            
            # Keep within bounds
            obstacle.x = max(config.OBSTACLE_RADIUS, min(config.SCREEN_WIDTH - config.OBSTACLE_RADIUS, obstacle.x))
            obstacle.y = max(config.OBSTACLE_RADIUS, min(config.SCREEN_HEIGHT - config.OBSTACLE_RADIUS, obstacle.y))


def check_collisions(state):
    """Check collisions between player and apples/obstacles."""
    player = state.player
    
    # Check apple collisions
    apples_to_remove = []
    for apple in state.apples:
        dx = player.x - apple.x
        dy = player.y - apple.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance < config.PLAYER_RADIUS + config.APPLE_RADIUS:
            apples_to_remove.append(apple)
            player.apples_collected += 1
    
    # Remove collected apples
    for apple in apples_to_remove:
        state.apples.remove(apple)
    
    # Check obstacle collisions
    for obstacle in state.obstacles:
        dx = player.x - obstacle.x
        dy = player.y - obstacle.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance < config.PLAYER_RADIUS + config.OBSTACLE_RADIUS:
            player.lives -= 1
            # Simple bounce effect
            player.vx = -player.vx * 2
            player.vy = -player.vy * 2
            
            # Remove obstacle that was hit
            state.obstacles.remove(obstacle)
            spawn_obstacle(state)
            break  # Only one collision per frame


def update_game_state(state, mouse_x, mouse_y, current_time, sounds=None):
    """Update all game state elements."""
    if state.game_over or state.game_won:
        return
    
    # Update player
    update_player(state, mouse_x, mouse_y)
    
    # Update obstacles
    update_obstacles(state)
    
    # Check collisions
    check_collisions(state)
    
    # Spawn new apples if needed
    if (len(state.apples) < config.MAX_APPLES and 
        current_time - state.last_apple_spawn > config.APPLE_SPAWN_INTERVAL):
        spawn_apple(state)
        state.last_apple_spawn = current_time
    
    # Check win/lose conditions
    if state.player.lives <= 0:
        state.game_over = True
    elif state.player.apples_collected >= config.APPLES_TO_WIN:
        state.game_won = True
