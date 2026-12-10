import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    # Parse inputs
    N = int(input_data[0])
    
    commands = []
    idx = 1
    for _ in range(N):
        exist = int(input_data[idx])
        new_c = int(input_data[idx + 1])
        direction = input_data[idx + 2].lower()
        commands.append((exist, new_c, direction))
        idx += 3

    target_cube = int(input_data[idx])

    # Sort commands by existing_cube, then new_cube
    commands.sort(key=lambda x: (x[0], x[1]))

    # Mappings to maintain cube positions
    # cube_pos: cube_number -> (row, col)
    # pos_grid: (row, col) -> cube_number
    cube_pos = {}
    pos_grid = {}

    # Direction vectors: (delta_row, delta_col)
    dir_map = {
        'top': (-1, 0),
        'up': (-1, 0),
        'down': (1, 0),
        'left': (0, -1),
        'right': (0, 1)
    }

    # Place the first existing cube at origin (0, 0)
    first_exist = commands[0][0]
    cube_pos[first_exist] = (0, 0)
    pos_grid[(0, 0)] = first_exist

    # Process each command
    for exist, new_c, direction in commands:
        if exist in cube_pos:
            r, c = cube_pos[exist]
            dr, dc = dir_map[direction]
            new_r, new_c_pos = r + dr, c + dc

            # Remove old cube at target coordinate if present
            if (new_r, new_c_pos) in pos_grid:
                old_cube = pos_grid[(new_r, new_c_pos)]
                if old_cube in cube_pos:
                    del cube_pos[old_cube]

            # Place new cube
            cube_pos[new_c] = (new_r, new_c_pos)
            pos_grid[(new_r, new_c_pos)] = new_c

    # Retrieve side values for target_cube
    if target_cube not in cube_pos:
        print("-1 -1 -1 -1")
        return

    tr, tc = cube_pos[target_cube]

    # Directions: Up, Down, Left, Right
    check_dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    result = []

    for dr, dc in check_dirs:
        neighbor_pos = (tr + dr, tc + dc)
        if neighbor_pos in pos_grid:
            result.append(str(pos_grid[neighbor_pos]))
        else:
            result.append("-1")

    print(" ".join(result))

if __name__ == "__main__":
    solve()