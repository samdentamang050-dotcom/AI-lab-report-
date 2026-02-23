import heapq
from collections import deque

# Goal state for 8 puzzle
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Movements for sliding tiles (up, down, left, right)
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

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

def a_star(start_state):
    """Solve the 8 puzzle problem using A* algorithm."""
    # Priority queue to store (f(n), g(n), state, blank_pos)
    open_list = []
    heapq.heappush(open_list, (manhattan_distance(start_state), 0, start_state, start_state.index(0)))
    
    # Set to keep track of visited states
    visited = set()
    visited.add(start_state)

    # Keep track of the path (for solution trace)
    came_from = {}

    while open_list:
        # Pop the state with the lowest f(n)
        _, g, current_state, blank_pos = heapq.heappop(open_list)

        # If we've reached the goal state
        if current_state == GOAL_STATE:
            solution = []
            while current_state in came_from:
                solution.append(current_state)
                current_state = came_from[current_state]
            solution.append(start_state)
            solution.reverse()
            return solution

        # Generate possible moves
        for move in MOVES:
            if is_valid_move(current_state, blank_pos, move):
                new_state, new_blank_pos = generate_new_state(current_state, blank_pos, move)
                
                if new_state not in visited:
                    visited.add(new_state)
                    h = manhattan_distance(new_state)
                    heapq.heappush(open_list, (g + 1 + h, g + 1, new_state, new_blank_pos))
                    came_from[new_state] = current_state

    return None  # If no solution exists (should not happen for valid 8-puzzle)

def print_solution(solution):
    """Print the solution steps."""
    if not solution:
        print("No solution found.")
        return

    for step in solution:
        print_state(step)
        print()

def print_state(state):
    """Print the state of the puzzle."""
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print("-" * 10)

if __name__ == "__main__":
    start_state = (1, 2, 3, 4, 5, 6, 7, 0, 8)  # Example initial state
    print("Solving the 8 puzzle with A* algorithm...\n")
    solution = a_star(start_state)
    print_solution(solution)
