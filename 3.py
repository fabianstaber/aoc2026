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

def count_rotated_squares(x,y):
    if not is_tree(x,y): return 0
    line_len = int(len(g[0])/2)

    squares = 0
    for a in range(1,line_len):
        for b in range(1,line_len):
            if is_tree(x+a,y+b) and is_tree(x-b,y+a) and is_tree(x+a-b,y+a+b): squares = squares+1
    return squares

def part_two():
    line_len = int(len(g[0])/2)
    squares_total = 0
    for x in range(line_len):
        for y in range(line_len):
            squares_total = squares_total + count_rotated_squares(x,y)

    return squares_total

if __name__ == "__main__":
    sol_part_one = part_one()
    sol_part_two = part_two()
    print("Part 1: " + str(sol_part_one))
    print("Part 2: " + str(sol_part_one+sol_part_two))