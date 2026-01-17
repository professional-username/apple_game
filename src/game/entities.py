"""
Data-only classes for game entities.
"""

class Player:
    """Player character data."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.lives = 3
        self.apples_collected = 0


class Apple:
    """Apple collectible data."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Obstacle:
    """Floating obstacle data."""
    
    def __init__(self, x, y, vx, vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        # Store base velocity for deceleration
        self.base_vx = vx
        self.base_vy = vy


class GameState:
    """Container for overall game state."""
    
    def __init__(self):
        self.player = None
        self.apples = []
        self.obstacles = []
        self.game_over = False
        self.game_won = False
        self.last_apple_spawn = 0
