# Rain Simulation

A high-performance 2D rain simulation built with Python and Pygame. This project simulates thousands of individual raindrops with a unique interactive parallax effect controlled by the mouse.

## Features

- **Massive Particle Count:** Efficiently renders and updates up to 10,000 raindrops simultaneously.
- **Interactive Parallax:** Rain direction and perspective shift dynamically based on mouse movement, creating a sense of 3D depth.
- **Dynamic Resizing:** The simulation handles window resizing on the fly, adjusting the spawn area and boundaries accordingly.
- **Randomized Environment:** Each drop has unique properties (length, speed, and color variants) for a natural, non-uniform look.
- **Windows Integration:** Utilizes `pywinstyles` for a sleek, themed window header.

## How it Works

The simulation uses a custom `Drop` class to manage each particle.

### Parallax Effect
Unlike standard rain simulations, the visual position of the rain is calculated using an offset:

$$\text{Offset} = \frac{\text{Center - MousePos}}{25}$$

This offset is applied during the draw call, meaning the raindrops appear to react to the "camera" movement as you move your mouse.

### Coordinate Wrapping
Raindrops are spawned in a region wider than the screen ($\text{SCREEN-WIDTH} \times 2$) to ensure that even when falling diagonally or shifting due to parallax, the screen remains fully populated with rain.

## Controls

- **Mouse Movement:** Move the mouse around the window to shift the perspective of the rain.
- **Window Resize:** Drag the corners of the window to change the simulation area; the rain will adapt automatically.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/davidanukam/rain-simulation.git
   cd rain-simulation
   ```

2. **Install dependencies:**
   ```bash
   pip install pygame pywinstyles
   ```

3. **Run the simulation:**
   ```bash
   python main.py
   ```

## Project Structure

- `main.py`: The simulation controller. Manages the Pygame lifecycle, window resizing, and the collection of drops.
- `drop.py`: The particle logic. Defines how individual drops fall, reset, and render with parallax offsets.
- `assets/`: Contains the `rain.png` window icon.
