
def part_one():
    matrix = []
    total_squares = 0

    with open('input.txt') as f:
        for line in f.readlines():
            matrix.append(list(line.strip()))

    for row_nr, row in enumerate(matrix):
        
        for col_nr, char in enumerate(row):
            pair_found_for_tree = False

            if not is_tree(char):
                continue

            first_tree = col_nr

            # Check if there is another tree on this line
            for next_col_nr, char in enumerate(row[col_nr + 1:]):
                if not is_tree(char):
                    continue

                second_tree = next_col_nr + first_tree + 1
                pair_found_for_tree = True

                if pair_found_for_tree:
                    check_row = row_nr + second_tree - first_tree
                    if check_row >= len(matrix):
                        continue

                    # check if there are trees in the corners
                    if (
                        is_tree(matrix[check_row][first_tree]) 
                        and
                        is_tree(matrix[check_row][second_tree])
                    ):
                        total_squares += 1

    return total_squares


def is_tree(character):
    return character == "#"


def part_two():
    return

if __name__ == '__main__':
    print('part one:', part_one())
