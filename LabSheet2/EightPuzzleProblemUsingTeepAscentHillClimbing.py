import random

# Goal state for the 8-puzzle
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Movements for sliding tiles (up, down, left, right)
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

def manhattan_distance(state):
    """Calculate the Manhattan distance heuristic for the given state."""
    distance = 0
    for i in range(9):
        value = state[i]
        if value == 0:
            continue  # Skip the empty space
        goal_pos = GOAL_STATE.index(value)
        current_row, current_col = divmod(i, 3)
        goal_row, goal_col = divmod(goal_pos, 3)
        distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance

def is_valid_move(state, blank_pos, move):
    """Check if the move is valid for the given blank position."""
    row, col = divmod(blank_pos, 3)
    new_row, new_col = row + move[0], col + move[1]
    return 0 <= new_row < 3 and 0 <= new_col < 3

def generate_new_state(state, blank_pos, move):
    """Generate a new state by moving the blank space in the given direction."""
    row, col = divmod(blank_pos, 3)
    new_row, new_col = row + move[0], col + move[1]
    new_blank_pos = new_row * 3 + new_col
    new_state = list(state)
    new_state[blank_pos], new_state[new_blank_pos] = new_state[new_blank_pos], new_state[blank_pos]
    return tuple(new_state), new_blank_pos

def steepest_ascent_hill_climbing(start_state):
    """Solve the 8-puzzle problem using Steepest Ascent Hill Climbing algorithm."""
    current_state = start_state
    blank_pos = start_state.index(0)

    # Keep track of the number of steps
    steps = 0

    while current_state != GOAL_STATE:
        neighbors = []
        for move in MOVES:
            if is_valid_move(current_state, blank_pos, move):
                new_state, new_blank_pos = generate_new_state(current_state, blank_pos, move)
                heuristic = manhattan_distance(new_state)
                neighbors.append((new_state, heuristic, new_blank_pos))
        
        if not neighbors:
            print("No solution found.")
            return None

        # Choose the best neighbor with the maximum heuristic value (steepest ascent)
        neighbors.sort(key=lambda x: x[1], reverse=True)  # Sort by heuristic (desc)
        best_neighbor = neighbors[0]

        # If the best neighbor does not improve the state, stop (local maximum)
        if best_neighbor[1] <= manhattan_distance(current_state):
            print("Local maximum reached.")
            return None
        
        # Move to the best neighbor
        current_state = best_neighbor[0]
        blank_pos = best_neighbor[2]
        steps += 1
        print(f"Step {steps}:")
        print_state(current_state)
    
    print("Goal Reached!")
    return current_state

def print_state(state):
    """Print the state of the puzzle in a readable format."""
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print("-" * 10)

if __name__ == "__main__":
    start_state = (1, 2, 3, 4, 5, 6, 7, 0, 8)  # Example initial state
    print("Solving the 8 puzzle with Steepest Ascent Hill Climbing algorithm...\n")
    final_state = steepest_ascent_hill_climbing(start_state)
    
    if final_state:
        print("Solution Path:")
        print_state(final_state)
