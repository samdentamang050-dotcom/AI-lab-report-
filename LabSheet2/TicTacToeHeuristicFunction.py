def ticTacToeHeuristicFunction(state,player):
    opponent='X' if player == 'O' else 'O'

    horizonalPlayerCount = 0
    verticalPlayerCount = 0
    horizonalOpponentCount = 0
    verticalOpponentCount = 0
    for i in range(3):
        playerChance = True
        opponentChance = True
        for j in range(3):
            if state[i][j] == ' ':
                continue
            if state[i][j] == player:
                opponentChance = False
            if state[i][j] == opponent:
                playerChance = False
        horizonalPlayerCount += 1 if playerChance else 0
        horizonalOpponentCount += 1 if opponentChance else 0

    for i in range(3):
        playerChance = True
        opponentChance = True
        for j in range(3):
            if state[j][i] == ' ':
                continue
            if state[j][i] == player:
                opponentChance = False
            if state[j][i] == opponent:
                playerChance = False
        verticalPlayerCount += 1 if playerChance else 0
        verticalOpponentCount += 1 if opponentChance else 0
    
    diagonalPlayerCount = 0
    diagonalOpponentCount = 0


    maindiagonalOpponentChance = True
    maindiagonalPlayerChance = True
    secondDiagonalOpponentChance = True
    secondDiagonalPlayerChance = True
    for i in range(3):
        for j in range(3):
            if i == j:
                if state[i][j] == ' ':
                    continue
                if state[i][j] == player:
                    maindiagonalOpponentChance = False
                if state[i][j] == opponent:
                    maindiagonalPlayerChance = False
            if i + j == 2:
                if state[i][j] == ' ':
                    continue
                if state[i][j] == player:
                    secondDiagonalOpponentChance = False
                if state[i][j] == opponent:
                    secondDiagonalPlayerChance = False
    diagonalPlayerCount += 1 if maindiagonalPlayerChance else 0
    diagonalOpponentCount += 1 if maindiagonalOpponentChance else 0
    diagonalPlayerCount += 1 if secondDiagonalPlayerChance else 0
    diagonalOpponentCount += 1 if secondDiagonalOpponentChance else 0
    
    heuristicValue = (horizonalPlayerCount + verticalPlayerCount + diagonalPlayerCount) - (horizonalOpponentCount + verticalOpponentCount + diagonalOpponentCount)
    return heuristicValue

state = [
    ['X', 'O', 'X'],
    [' ', 'X', ' '],
    ['O', ' ', 'O'] ]
print(ticTacToeHeuristicFunction(state,'X'))