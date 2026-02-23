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

class VaccumCleanerReflexAgent:
    def __init__(self,environment):
        self.environment = environment
        self.currentPosition = [0, 0]  # Starting position of the agent
        self.option=['right','down','up','left']

    def clean(self):
        if self.environment.env[self.currentPosition[0]][self.currentPosition[1]] == 1:
            self.environment.env[self.currentPosition[0]][self.currentPosition[1]] = 0

    def choice(self) -> str:
        decison = random.choice(self.option)
        return decison
    
    def move(self):
        decison = self.choice()
        if decison == 'right' and (self.currentPosition[0] + 1) < self.environment.cols:#if the decision is to move right and the new position is within bounds
            self.currentPosition[0] =+ 1 # Move right
        elif decison == 'left' and (self.currentPosition[0] - 1) >= 0:
            self.currentPosition[0] =- 1 # Move left            
        elif decison == 'down' and self.currentPosition[1]+1 < self.environment.rows:
            self.currentPosition[1] += 1 # Move down
        elif decison == 'up' and self.currentPosition[1]-1 >= 0:
            self.currentPosition[1] -= 1 # Move up
        else:
            self.move();  # If no valid move, try another move
def main():
    env = Environment(5,5)
    print("Initial Environment:")
    env.display()

    agent = VaccumCleanerReflexAgent(env)
    
    try:
        while not env.isCleaned() :
            agent.clean()
            agent.move()
        print("Final Environment after cleaning:")
        env.display()
    except KeyboardInterrupt:    
        print("Cleaning interrupted by user.")
        env.display()

if __name__ == "__main__":
    main()