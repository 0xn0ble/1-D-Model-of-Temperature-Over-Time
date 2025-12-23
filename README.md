# 1D Heat Diffusion Simulation

This project is a Python-based simulation of the one-dimensional (1D) heat equation, demonstrating how temperature changes and diffuses over time. It serves as a simplified introduction to the numerical models used in weather prediction.

## Governing Equation

The simulation models the 1D heat equation:
`∂T/∂t = α * (∂²T/∂x²)`

Where:
*   `T(x,t)` = temperature at position `x` and time `t`
*   `α` = thermal diffusivity of the medium

The program uses a finite difference method to solve this equation and `matplotlib` to visualize the results in real-time.

## How to Run

1.  **Ensure you have Python and `matplotlib` installed.**
    ```bash
    pip install matplotlib
    ```

2.  **Run the script from your terminal:**
    ```bash
    python src/main.py
    ```

3.  **Enter the required parameters when prompted:**
    *   Length of the domain (m)
    *   Spatial step size Δx (cm)
    *   Total number of simulation steps

The script will then open a plot window showing the live diffusion process.

## Key Features

*   **User-defined parameters:** Control the simulation's domain and duration.
*   **Numerical Stability:** Automatically calculates a stable time step (`Δt`) to ensure a robust simulation.
*   **Boundary Conditions:** Implements Neumann boundary conditions (zero flux) to simulate insulated ends.
*   **Live Visualization:** Displays the evolving temperature profile using `matplotlib`.
