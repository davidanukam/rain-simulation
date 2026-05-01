import pygame as py
import pywinstyles
import sys

from drop import Drop


def resize(w, h):
    """
    Updates the global screen dimensions within the Drop class.\\
    This ensures particles wrap correctly when the window is resized.
    """
    WIDTH, HEIGHT = w, h
    Drop.SCREEN_WIDTH, Drop.SCREEN_HEIGHT = WIDTH, HEIGHT


def main():
    """
    Main loop for the Rain Simulation.\\
    Handles droplet initialization, physics updates, and window event polling.
    """
    py.init()

    # --- Configuration ---
    WIDTH, HEIGHT = 1280, 720
    FPS = 60

    # --- Display Setup ---
    # The py.RESIZABLE flag allows the user to change window dimensions during runtime
    screen = py.display.set_mode((WIDTH, HEIGHT), py.RESIZABLE)
    py.display.set_caption("Rain Simulation")

    # Load icon and apply Windows-specific header styling
    icon = py.image.load("../assets/rain.png")
    py.display.set_icon(icon)
    pywinstyles.change_header_color(screen, "black")

    clock = py.time.Clock()

    # --- Droplet Initialization ---
    # Inject initial screen dimensions into the Drop class before instantiation
    Drop.SCREEN_WIDTH, Drop.SCREEN_HEIGHT = WIDTH, HEIGHT

    # Create a list of 10,000 rain droplets
    drops = [Drop() for _ in range(10000)]

    # --- Main Loop ---
    running = True
    while running:
        # 1. Event Handling & Resize Sync
        # Continually update dimensions in case the user drags the window corner
        resize(screen.get_width(), screen.get_height())

        for event in py.event.get():
            if event.type == py.QUIT:
                running = False

        # 2. Physics Update
        for drop in drops:
            drop.fall()

        # 3. Rendering
        screen.fill("black")

        for drop in drops:
            drop.draw(screen)

        # Refresh display and cap frame rate
        py.display.flip()
        clock.tick(FPS)

    # --- Cleanup ---
    py.quit()
    sys.exit()


if __name__ == "__main__":
    main()
