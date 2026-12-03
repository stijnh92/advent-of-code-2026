PATTERN = 'roygbv'
with open('input.txt') as f:
    directions = list(f.read().strip())

def part_one(directions):
    distance = 0
    previous_direction = PATTERN[0]
    for direction in directions:
        steps = PATTERN.find(direction) - PATTERN.find(previous_direction)
        if steps <= 0:
            steps += len(PATTERN)

        distance += steps
        previous_direction = direction

    return distance

def part_two():
    counts = {}
    for direction in directions:
        counts[direction] = counts.get(direction, 0) + 1

    sorted = []

    # pattern roygbv should be reversed except the 'r' should stay first
    for c in list(PATTERN[0] + PATTERN[:0:-1]):
        if c in counts.keys():
            for _ in range(counts[c]):
                sorted.append(c)

    # call part one with the sorted list
    return part_one(sorted)


if __name__ == '__main__':
    print('part one:', part_one(directions))
    print('part two:', part_two())
