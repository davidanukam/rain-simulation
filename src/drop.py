import pygame as py
import random


class Drop:
    """
    Represents a single raindrop in the simulation.\\
    Includes logic for movement, resetting once off-screen, and parallax rendering.
    """

    # Static boundaries updated by the main simulation loop
    SCREEN_WIDTH = 0
    SCREEN_HEIGHT = 0

    def __init__(self):
        # Initialize droplet properties
        self.reset()

    def draw(self, surface):
        """
        Renders the droplet as a line.\\
        Calculates a parallax offset based on the mouse position relative
        to the center of the screen.
        """
        pos = py.mouse.get_pos()
        divi = 25  # Strength of the parallax effect (higher = subtle)

        # Calculate visual shift based on mouse distance from screen center
        self.x_offset = (self.SCREEN_WIDTH // 2 - pos[0]) // divi
        self.y_offset = (self.SCREEN_HEIGHT // 2 - pos[1]) // divi

        # Only draw if the particle (with offset) is within the visible screen area
        if (0 < self.x + self.x_offset < self.SCREEN_WIDTH) and (
            0 < self.y + self.y_offset < self.SCREEN_HEIGHT
        ):
            py.draw.line(
                surface,
                random.choice(["white", "lightblue"]),
                (self.x + self.x_offset, self.y + self.y_offset),
                (
                    self.x - self.l + self.x_offset,  # x endpoint based on length 'l'
                    self.y + self.l + self.y_offset,  # y endpoint based on length 'l'
                ),
            )

    def reset(self):
        """
        Randomizes the droplet's position, length, and speed.\\
        Rain starts above the screen to ensure a continuous stream.
        """
        # Start at a random X (wider than screen to account for diagonal fall)
        self.x = random.randint(0, self.SCREEN_WIDTH * 2)
        # Start at a random Y above the top edge
        self.y = random.randint(-self.SCREEN_HEIGHT, 0)

        # Random length of the raindrop line
        self.l = random.randint(1, 10)

        # Speed and velocity components
        self.speed = random.uniform(1, 5)
        self.vx = self.speed
        self.vy = self.speed

        self.x_offset = 0
        self.y_offset = 0

    def fall(self):
        """
        Updates the position of the droplet based on its velocity.\\
        Resets the droplet if it falls significantly past the bottom boundary.
        """
        self.x -= self.vx
        self.y += self.vy

        # Check if the drop has left the screen (accounting for parallax offset)
        if self.y + self.y_offset > self.SCREEN_HEIGHT + 200:
            self.reset()
