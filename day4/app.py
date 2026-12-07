
def part_one(barcodes):
    total = 0
    for barcode in barcodes:
        total += minimum_instructions(barcode)

    return total

def part_two(barcode):
    return minimum_instructions(barcode)

def minimum_instructions(barcode):
    for length in range(1, len(barcode) + 1):
        instructions = [None] * length

        for position, color in enumerate(barcode):
            if color == "?":
                continue

            slot = position % length

            if instructions[slot] is None:
                instructions[slot] = color
            elif instructions[slot] != color:
                break
        else:
            # only gets here if inner loop finishes without a break
            return length


if __name__ == '__main__':
    barcodes = []
    with open('input.txt') as f:
        barcodes = [line.strip() for line in f]

    print('part one:', part_one(barcodes))
    print('part two:', part_two("".join(barcodes)))
