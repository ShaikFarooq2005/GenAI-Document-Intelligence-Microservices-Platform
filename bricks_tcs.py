import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    N = int(input_data[0])
    lines = input_data[1:N+1]
    
    grid = []
    brick_id_grid = []
    
    start_pos = None
    end_pos = None
    
    brick_counter = 0
    
    # Parse input into an N x N grid and assign unique IDs to each distinct brick
    for r in range(N):
        line = lines[r]
        row_types = []
        row_ids = []
        
        i = 0
        while i < len(line):
            count_str = ""
            while i < len(line) and line[i].isdigit():
                count_str += line[i]
                i += 1
            length = int(count_str)
            b_type = line[i]
            i += 1
            
            # Create a unique ID for each contiguous brick block
            brick_id = brick_counter
            brick_counter += 1
            
            for c in range(length):
                c_idx = len(row_types)
                row_types.append(b_type)
                row_ids.append(brick_id)
                
                if b_type == 'S':
                    start_pos = (r, c_idx)
                elif b_type == 'D':
                    end_pos = (r, c_idx)
                    
        grid.append(row_types)
        brick_id_grid.append(row_ids)

    # Dijkstra's Algorithm
    # Priority Queue stores: (bricks_broken_count, row, col)
    pq = [(0, start_pos[0], start_pos[1])]
    
    # Track minimum bricks broken to reach each cell
    min_cost = {}
    min_cost[start_pos] = 0
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while pq:
        cost, r, c = heapq.heappop(pq)
        
        if (r, c) == end_pos:
            print(cost)
            return
            
        if cost > min_cost.get((r, c), float('inf')):
            continue
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < N and 0 <= nc < N:
                neighbor_type = grid[nr][nc]
                
                # Cannot step on Red Bricks
                if neighbor_type == 'R':
                    continue
                
                # Stepping on a Green Brick increases cost by 1 unit
                step_cost = 1 if neighbor_type == 'G' else 0
                new_cost = cost + step_cost
                
                if new_cost < min_cost.get((nr, nc), float('inf')):
                    min_cost[(nr, nc)] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))

if __name__ == "__main__":
    solve()