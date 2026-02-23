import numpy as np

# Define the objective function (1D function: f(x) = x^2 + 10 * sin(x))
def objective_function(x):
    return x**2 + 10 * np.sin(x)

# Simulated Annealing Algorithm
def simulated_annealing(initial_state, temperature_schedule, max_iterations=1000):
    current_state = initial_state
    current_value = objective_function(current_state)
    temperature = 1.0  # Initial temperature
    best_state = current_state
    best_value = current_value
    
    # List to store probabilities of accepting worse solutions
    acceptance_probabilities = []

    # Iterate through the temperature schedule
    for iteration in range(max_iterations):
        # New candidate state (random neighbor)
        new_state = current_state + np.random.uniform(-1, 1)  # Move randomly in the space
        new_value = objective_function(new_state)

        # Calculate the change in the objective function
        delta_e = new_value - current_value

        # If the new state is better, accept it
        if delta_e < 0:
            current_state = new_state
            current_value = new_value
            # Update the best solution
            if current_value < best_value:
                best_state = current_state
                best_value = current_value
        else:
            # If the new state is worse, accept it with some probability
            acceptance_probability = np.exp(-delta_e / temperature)
            acceptance_probabilities.append(acceptance_probability)
            if np.random.rand() < acceptance_probability:
                current_state = new_state
                current_value = new_value
        
        # Update the temperature according to the temperature schedule
        temperature = temperature_schedule(temperature)

    return best_state, best_value, acceptance_probabilities

# Temperature schedule (cooling rate)
def temperature_schedule(temperature, alpha=0.99):
    return temperature * alpha

# Main function
def main():
    initial_state = 10  # Start at some random point
    best_state, best_value, acceptance_probabilities = simulated_annealing(
        initial_state, temperature_schedule, max_iterations=200
    )

    print(f"Best State: {best_state}")
    print(f"Best Value: {best_value}")

    # Print acceptance probabilities for each iteration
    print("\nAcceptance Probabilities (for accepting worse solutions):")
    for i, prob in enumerate(acceptance_probabilities):
        print(f"Iteration {i+1}: Acceptance Probability = {prob:.4f}")

if __name__ == "__main__":
    main()
