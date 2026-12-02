puzzel = open("input.txt").read().strip()

# Part One
currentPosition = 0
route = 0

color = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
for befehl in puzzel:
    goal = color[befehl]
    steps = (goal - currentPosition) % 6
    if steps == 0:
        steps = 6
    route += steps
    currentPosition = goal
print(route)

# Part Two
currentPosition = 0
route = 0

newOrder = ["r","v","b","g","y","o"]
sortedText = sorted(puzzel, key=lambda char: newOrder.index(char))

for befehl in sortedText:
    goal = color[befehl]
    steps = (goal - currentPosition) % 6
    if steps == 0:
        steps = 6
    route += steps
    currentPosition = goal
print(route)
