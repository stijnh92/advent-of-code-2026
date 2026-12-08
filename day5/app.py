from itertools import product
from collections import deque

def part_one(buttons):
    return sum({
        get_value(combination)
        for combination in product(buttons, repeat=3)
    })

def part_two(buttons):
    seen = {0}
    queue = deque([0])

    while queue:
        current = queue.popleft()

        for button in buttons:
            new_value = get_value([button], start=current)

            if new_value not in seen:
                seen.add(new_value)
                queue.append(new_value)

    return sum(seen)

def get_value(buttons, start=0):
    
    for button in buttons:
        if button == '[oct]':
            new_val = oct(start)[2:]
        elif button == '[bksp]':
            new_val = str(start)[:-1]
        elif '*' in button:
            new_val = start * int(button[2])
        elif '/' in button:
            new_val = int(start / int(button[2]))
        elif '->' in button:
            replace = str(start)
            new_val = str.replace(str(replace), button[1], button[4])
        else:
            new_val = str(start) + button[1]

        if(len(str(new_val))) >= 5:
            new_val = start
        else:
            start = new_val

        if start == '':
            start = 0
        start = int(start)

    return start

if __name__ == '__main__':
    barcodes = []
    with open('input.txt') as f:
        buttons = f.readline().split(' ')

    print('part one:', part_one(buttons))
    print('part two:', part_two(buttons))
