from get_input import get_input

i = get_input('3')

g = [list(line + '.' * len(line)) for line in i.splitlines()]
g += [['.'] * len(g[0]) for _ in range(len(g))]

def print_grid():
    for l in g:
        print(l)

def is_tree(x,y):
    if g[x][y] == '#': return True
    return False

def count_squares(x,y):
    if not is_tree(x,y): return 0
    line_len = int(len(g[0])/2)
    squares = 0
    for i in range(1,line_len):
        if is_tree(x+i,y) and is_tree(x+i,y-i) and is_tree(x,y-i): squares = squares+1
    return squares
        

def part_one():
    print_grid()
    line_len = int(len(g[0])/2)
    squares_total = 0
    for x in range(line_len):
        for y in range(line_len):
            squares_total = squares_total + count_squares(x,y)

    return squares_total

def part_two():
    pass

if __name__ == "__main__":
    print("Part 1: " + str(part_one()))
    print("Part 2: " + str(part_two()))