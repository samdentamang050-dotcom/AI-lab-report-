import copy
class WaterJug:
    def __init__(self, capacity):
        self.capacity = capacity
        self.current_amount = 0

    def fill(self):
        self.current_amount = self.capacity

    def empty(self):
        self.current_amount = 0

    def pour_into(self, other_jug: WaterJug):
        if(self.current_amount + other_jug.current_amount) <= other_jug.capacity:
            other_jug.current_amount += self.current_amount
            self.current_amount = 0
        else:
            self.current_amount = other_jug.current_amount+self.current_amount - other_jug.capacity
            other_jug.current_amount = other_jug.capacity
    
def goalTest(jug1: WaterJug, jug2: WaterJug, target_amount):
    return jug1.current_amount == target_amount or jug2.current_amount == target_amount

def successor(jug1: WaterJug, jug2: WaterJug):
    possible_actions = {}

    # 1 Fill jug1
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug1.fill()
    possible_actions[1] = (temp_jug1.current_amount, temp_jug2.current_amount)

    # 2 Fill jug2
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug2.fill()
    possible_actions[2] = (temp_jug1.current_amount, temp_jug2.current_amount)

    # 3 Empty jug1
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug1.empty()
    possible_actions[3] = (temp_jug1.current_amount, temp_jug2.current_amount)

    # 4 Empty jug2
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug2.empty()
    possible_actions[4] = (temp_jug1.current_amount, temp_jug2.current_amount)

    # 5 Pour jug1 into jug2
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug1.pour_into(temp_jug2)
    possible_actions[5] = (temp_jug1.current_amount, temp_jug2.current_amount)

    # 6 Pour jug2 into jug1
    temp_jug1 = copy.deepcopy(jug1)
    temp_jug2 = copy.deepcopy(jug2)
    temp_jug2.pour_into(temp_jug1)
    possible_actions[6] = (temp_jug1.current_amount, temp_jug2.current_amount)

    return possible_actions

def action(n,jug1: WaterJug, jug2: WaterJug):
    if n == 1:
        jug1.fill()
    elif n == 2:
        jug2.fill()
    elif n == 3:
        jug1.empty()
    elif n == 4:
        jug2.empty()
    elif n == 5:
        jug1.pour_into(jug2)
    else:
        jug2.pour_into(jug1)

def dfs(jug1: WaterJug, jug2: WaterJug, target_amount, visited=None):
    if visited is None:
        visited = set()

    if goalTest(jug1, jug2, target_amount):
        return [(jug1.current_amount, jug2.current_amount)]

    visited.add((jug1.current_amount, jug2.current_amount))
    for action_num in range(1, 7):
        new_jug1 = copy.deepcopy(jug1)
        new_jug2 = copy.deepcopy(jug2)
        action(action_num, new_jug1, new_jug2)

        if (new_jug1.current_amount, new_jug2.current_amount) not in visited:
            result = dfs(new_jug1, new_jug2, target_amount, visited)
            if result is not None:
                return [(jug1.current_amount, jug2.current_amount)] + result
    

    return None
def main():
    jug1 = WaterJug(4)
    jug2 = WaterJug(3)
    target_amount = 1
    
    result = dfs(jug1, jug2, target_amount)
    if result:
        for state in result:
            print(state)
    else:
        print("No solution found.")

if __name__ == "__main__":
    main()
