# Initial state
monkeyLocation = "A"
bananaLocation = "B"
boxLocation = "C"
hasBanana = False
isOnBox = False

# Actions
def moveMonkey(toLocation):
    global monkeyLocation
    print(f"Monkey moves from {monkeyLocation} to {toLocation}")
    monkeyLocation = toLocation

def pushBox(toLocation):
    global boxLocation, monkeyLocation
    if monkeyLocation == boxLocation:
        print(f"Monkey pushes the box from {boxLocation} to {toLocation}")
        boxLocation = toLocation
        monkeyLocation = toLocation
    else:
        print("Monkey cannot push the box, not at box location")

def climbBox():
    global isOnBox
    if monkeyLocation == boxLocation:
        print("Monkey climbs the box")
        isOnBox = True
    else:
        print("Monkey cannot climb, box is not here")

def grabBanana():
    global hasBanana
    if isOnBox and monkeyLocation == bananaLocation:
        print("Monkey grabs the banana!")
        hasBanana = True
    else:
        print("Monkey cannot reach the banana yet")

# Automated planning function
def solveMonkeyBanana():
    global monkeyLocation, boxLocation, bananaLocation, isOnBox
    # Step 1: Move monkey near the box if not already there
    if monkeyLocation != boxLocation:
        moveMonkey(boxLocation)
    
    # Step 2: Push box under the banana if it's not already there
    if boxLocation != bananaLocation:
        pushBox(bananaLocation)
    
    # Step 3: Climb the box
    climbBox()
    
    # Step 4: Grab the banana
    grabBanana()

solveMonkeyBanana()
