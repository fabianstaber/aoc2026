from get_input import get_input
from functools import cmp_to_key

i = get_input('2')

waypoints = "roygbv"*len(i)

def part_one():
    pos=1
    for p in i:
        pos = waypoints.find(p,pos+1)
    return pos

def part_two():

    def compare(a,b):
        COLORS = {"r": 1, "v": 2, "b": 3, "g": 4, "y": 5, "o": 6}
        if a == 'r': return -1
        if b == 'r': return 1
        if (COLORS[a]>COLORS[b]): return 1
        if (COLORS[a]<COLORS[b]): return -1
        return 0

    i_sorted = ''.join(sorted(i, key=cmp_to_key(compare)))

    pos=1
    for p in i_sorted:
        pos = waypoints.find(p,pos+1)
    return pos

    

if __name__ == "__main__":
    print("Part 1: " + str(part_one()))
    print("Part 2: " + str(part_two()))