"""
1D model of temperature change over time using the heat equation:
∂T/∂t = α ∂²T/∂x²

where:
α = thermal diffusivity (2.0e-5 m²/s for air at 20°C)
T = temperature
t = time
x = spatial coordinate
"""

import matplotlib.pyplot as plt

# Thermal diffusivity of air at 20°C (m²/s)
α = 2.0e-5

# Get simulation parameters from user
while True:
    try:
        L = float(input("Length of domain (m): "))
        if L <= 0:
            print("Length must be positive. Try again.")
            continue
            
        Δx = float(input("Spatial step size Δx (cm): "))
        if Δx <= 0 or Δx > L:
            print(f"Δx must be positive and less than {L}. Try again.")
            continue
            
        total_steps = int(input("Total simulation steps: "))
        if total_steps <= 0:
            print("Number of steps must be positive. Try again.")
            continue
            
        break
    except ValueError:
        print("Please enter a valid number.")

# Calculate grid parameters
N = int(L / Δx) + 1  # Number of grid points

# Ensure stability: Δt <= 0.5 * (Δx² / α)
# Using a safety factor of 0.4 instead of 0.5 for extra stability
Δt = 0.4 * (Δx**2 / α)
λ = α * Δt / (Δx**2)  # Diffusion number

print(f"Time step Δt = {Δt:.4f} s")
print(f"Diffusion number λ = {λ:.4f}")
print(f"Simulation duration = {total_steps * Δt:.2f} s")

# Initialize spatial grid and temperature field
x = [i * Δx for i in range(N)]
T = [10.0 for _ in range(N)]  # Initial temperature

# Create a hot spot in the center
center_index = N // 2
T[center_index] = 20.0

# Set up plot
plt.ion()  # Interactive mode on
fig, ax = plt.subplots()
line, = ax.plot(x, T)
ax.set_xlabel("Position (m)")
ax.set_ylabel("Temperature (°C)")
ax.set_title("1D Heat Diffusion Simulation")
ax.grid(True)

# Main simulation loop
for step in range(total_steps):
    T_new = T.copy()  # Create a copy for the new temperature field
    
    # Update interior points using finite difference method
    for i in range(1, N-1):
        T_new[i] = T[i] + λ * (T[i+1] - 2*T[i] + T[i-1])
    
    # Apply Neumann boundary conditions (zero flux)
    T_new[0] = T_new[1]      # Left boundary
    T_new[-1] = T_new[-2]    # Right boundary
    
    T = T_new  # Update temperature field for next iteration
    
    # Update plot every 5 steps
    if step % 5 == 0:
        line.set_ydata(T)
        ax.relim()
        ax.autoscale_view()
        ax.set_title(f"Step {step}/{total_steps}, Time = {step*Δt:.2f} s")
        fig.canvas.draw()
        fig.canvas.flush_events()
        plt.pause(0.01)

# Final plot
plt.ioff()  # Turn off interactive mode
plt.figure(figsize=(10, 6))
plt.plot(x, T)
plt.xlabel("Position (m)")
plt.ylabel("Temperature (°C)")
plt.title(f"Final Temperature Distribution after {total_steps} steps\n"
          f"(Total time = {total_steps*Δt:.2f} s, Δx = {Δx} cm, Δt = {Δt:.4f} s)")
plt.grid(True)
plt.show()