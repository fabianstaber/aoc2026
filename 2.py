from get_input import get_input

i = get_input('2')

waypoints = "roygbv"*len(i)

def part_one():
    pos=1
    for p in i:
        pos = waypoints.find(p,pos+1)
    return pos

def part_two():
    pass

if __name__ == "__main__":
    print("Part 1: " + str(part_one()))
    print("Part 2: " + str(part_two()))