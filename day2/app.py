PATTERN = 'roygbv'
with open('input.txt') as f:
    directions = list(f.read().strip())

distance = 0
previous_direction = PATTERN[0]
for direction in directions:
    steps = PATTERN.find(direction) - PATTERN.find(previous_direction)
    if steps <= 0:
        steps += len(PATTERN)

    distance += steps
    previous_direction = direction

print(distance)
