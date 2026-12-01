from get_input import get_input
from collections import Counter

i = get_input('1')
il = i.split()
cnt = Counter(il)

def part_one():
    prod = 1
    for e,_ in cnt.most_common(3):
        prod = prod * int(e)
    return prod

def part_two():
    prod = 1
    for e,_ in cnt.most_common()[-3:]:
        prod = prod * int(e)
    return prod

if __name__ == "__main__":
    print("Part 1: " + str(part_one()))
    print("Part 2: " + str(part_two()))