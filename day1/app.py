with open('input.txt') as f:
    numbers = [int(line) for line in f]

counts = {}
for number in numbers:
    counts[number] = counts.get(number, 0) + 1

# Change this to False for question 2 (sort by least common)
sort_by_most_common = True
most_common = sorted(
    counts.items(),
    key=lambda item: item[1],
    reverse=sort_by_most_common,
)[:3]

total = most_common[0][0] * most_common[1][0] * most_common[2][0]
print(total)
