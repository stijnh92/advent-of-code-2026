
def part_one():
    total_squares = 0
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



def part_two():
    total_squares = 0
    rows = len(matrix)
    columns = len(matrix[0])

    for row_nr in range(0, rows):
        for col_nr in range(0, columns):
            d = 1
            while row_nr + d < rows and col_nr + d < columns:
                for x in range(0, d):
                    if (
                        is_tree(matrix[row_nr][col_nr + x]) 
                        and is_tree(matrix[row_nr + x][col_nr + d]) 
                        and is_tree(matrix[row_nr + d][col_nr + d - x]) 
                        and is_tree(matrix[row_nr + d - x][col_nr])
                    ):
                        total_squares += 1
                d += 1

    return total_squares


def is_tree(character):
    return character == "#"

if __name__ == '__main__':
    matrix = []
    with open('input.txt') as f:
        for line in f.readlines():
            matrix.append(list(line.strip()))

    print('part one:', part_one())
    print('part two:', part_two())
