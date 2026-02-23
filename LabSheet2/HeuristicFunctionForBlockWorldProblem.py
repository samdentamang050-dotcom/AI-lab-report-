
def globalHeuristicForBlockWorld(currentState):
    goalState = ('A','B','C','D')
    heuristivcValue = 0;
    for i in range(1,len(currentState)):
        if currentState[i] == goalState[i]:
            heuristivcValue += 1*i;
        else:
            heuristivcValue -= 1*i;
            
    return heuristivcValue

print(globalHeuristicForBlockWorld(('B','C','D','A')))