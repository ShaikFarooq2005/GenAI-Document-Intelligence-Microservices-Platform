import sys

# Increase recursion depth for DFS traversal up to T=25
sys.setrecursionlimit(2000)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    idx = 0
    N = int(input_data[idx])
    M = int(input_data[idx + 1])
    idx += 2

    # Read grid
    grid = []
    for _ in range(N):
        row = input_data[idx : idx + M]
        grid.append(row)
        idx += M

    T = int(input_data[idx])
    I = int(input_data[idx + 1])
    idx += 2

    # allowed[t][r][c] indicates if cell (r, c) is allowed at time step t (1-indexed)
    allowed = [[[True] * M for _ in range(N)] for _ in range(T + 1)]

    # Parse clues
    for _ in range(I):
        t = int(input_data[idx])
        x1 = int(input_data[idx + 1]) - 1
        y1 = int(input_data[idx + 2]) - 1
        x2 = int(input_data[idx + 3]) - 1
        y2 = int(input_data[idx + 4]) - 1
        idx += 5

        # Mark excluded subgrid cells as False
        for r in range(x1, x2 + 1):
            for c in range(y1, y2 + 1):
                if 0 <= r < N and 0 <= c < M and 1 <= t <= T:
                    allowed[t][r][c] = False

    # Validation check: Ensure every time step has at least one valid cell
    for t in range(1, T + 1):
        has_allowed_cell = False
        for r in range(N):
            for c in range(M):
                if allowed[t][r][c]:
                    has_allowed_cell = True
                    break
            if has_allowed_cell:
                break
        if not has_allowed_cell:
            print("Not enough clues")
            return

    possible_keys = set()
    visited = [[False] * M for _ in range(N)]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dfs(r, c, step, current_path):
        if step == T:
            possible_keys.add("".join(current_path))
            return

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < N and 0 <= nc < M and not visited[nr][nc]:
                if allowed[step + 1][nr][nc]:
                    visited[nr][nc] = True
                    current_path.append(grid[nr][nc])
                    dfs(nr, nc, step + 1, current_path)
                    current_path.pop()
                    visited[nr][nc] = False

    # Start DFS from all allowed cells at time t = 1
    for r in range(N):
        for c in range(M):
            if allowed[1][r][c]:
                visited[r][c] = True
                dfs(r, c, 1, [grid[r][c]])
                visited[r][c] = False

    # Output result
    if len(possible_keys) == 1:
        print(next(iter(possible_keys)))
    else:
        print("Not enough clues")

if __name__ == "__main__":
    solve()