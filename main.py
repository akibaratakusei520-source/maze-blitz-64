import glob
import os


def solve_one(rows, width):
    # Pad the maze with a wall border so neighbour steps need no
    # bounds checks: stepping off an edge lands on '#'.
    w = width + 2
    wall = b"#" * w
    grid = wall + b"".join(b"#" + row + b"#" for row in rows) + wall
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    steps = 0
    while frontier:
        nxt = []
        append = nxt.append
        for pos in frontier:
            if pos == goal:
                return steps
            for nb in (pos - 1, pos + 1, pos - w, pos + w):
                if not seen[nb] and grid[nb] != 35:  # not '#'
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
        steps += 1
    return -1


def main():
    in_path = glob.glob("/input/*")[0]
    tokens = open(in_path, "rb").read().split()
    answers = []
    i = 1
    for _ in range(int(tokens[0])):
        r, c = int(tokens[i]), int(tokens[i + 1])
        i += 2
        answers.append(str(solve_one(tokens[i:i + r], c)))
        i += r
    out_path = "/output/" + os.path.basename(in_path)[:-3] + ".out"
    with open(out_path, "w") as f:
        f.write("\n".join(answers) + "\n")


main()
