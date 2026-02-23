import random

class Environment:
    def __init__(self,rows,cols):
        self.rows = rows
        self.cols = cols
        self.env= [[random.randint(0, 1) for j in range(cols)] for i in range(rows)]

    def display(self):
        for i in range(self.cols):
            for j in range(self.rows):
                print(self.env[i][j], end='\t')
            print()

    def isCleaned(self):
        for i in range(self.cols):
            for j in range(self.rows):
                if self.env[i][j] == 1:
                    return False
        return True

class VaccumCleanerModelBasedAgent:
    def __init__(self,environment):
        self.environment = environment
        self.currentPosition = [0, 0]  # Starting position of the agent
        self.option=['right','down','up','left']
        self.visited=set() # To keep track of visited positions

    def isVisited(self, x, y):
        return (x, y) in self.visited

    def clean(self):
        if self.environment.env[self.currentPosition[0]][self.currentPosition[1]] == 1:
            self.environment.env[self.currentPosition[0]][self.currentPosition[1]] = 0 #mark the current position as cleaned
            self.visited.add((self.currentPosition[0], self.currentPosition[1]))#add the current cleaned position to visited set

    def choice(self) -> str:
        decison = random.choice(self.option)
        return decison
    
    def move(self):
        decison = self.choice()
        if decison == 'right' and (self.currentPosition[0] + 1) < self.environment.cols and not self.isVisited(self.currentPosition[0] + 1, self.currentPosition[1]):#if the decision is to move right and the new position is within bounds and not visited
            self.currentPosition[0] += 1 # Move right
        elif decison == 'left' and (self.currentPosition[0] - 1) >= 0 and not self.isVisited(self.currentPosition[0] - 1, self.currentPosition[1]):
            self.currentPosition[0] -= 1 # Move left            
        elif decison == 'down' and self.currentPosition[1]+1 < self.environment.rows and not self.isVisited(self.currentPosition[0], self.currentPosition[1] + 1):
            self.currentPosition[1] += 1 # Move down
        elif decison == 'up' and self.currentPosition[1]-1 >= 0 and not self.isVisited(self.currentPosition[0], self.currentPosition[1] - 1):
            self.currentPosition[1] -= 1 # Move up
        else:
            self.move();  # If no valid move, try another move

def main():
    env = Environment(5,5)
    print("Initial Environment:")
    env.display()
    agent = VaccumCleanerModelBasedAgent(env)

    try:
        while not env.isCleaned() :
            agent.clean()
            agent.move()
        print("Final Environment after cleaning:")
        env.display()
    except KeyboardInterrupt:    
        print("Cleaning interrupted by user.")
        env.display()
    except RecursionError:
        print("Stucked in a state with no unvisited neighbors. Cleaning interrupted.")
        env.display()

if __name__ == "__main__":
    main()