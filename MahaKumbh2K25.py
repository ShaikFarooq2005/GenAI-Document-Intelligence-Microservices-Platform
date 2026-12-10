import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    # Parse total stations (N) and routes (M)
    N = int(input_data[0])
    M = int(input_data[1])

    adj = {i: [] for i in range(1, N + 1)}
    
    idx = 2
    for _ in range(M):
        u = int(input_data[idx])
        v = int(input_data[idx + 1])
        travel_time = int(input_data[idx + 2])
        adj[u].append((v, travel_time))
        adj[v].append((u, travel_time))  # Bi-directional rail routes
        idx += 3

    source = int(input_data[idx])
    destination = int(input_data[idx + 1])

    # Minimum travel time tracking
    min_time = {i: float('inf') for i in range(1, N + 1)}
    min_time[source] = 0

    # Priority Queue: (current_time, current_station)
    pq = [(0, source)]

    while pq:
        curr_time, u = heapq.heappop(pq)

        if curr_time > min_time[u]:
            continue

        if u == destination:
            print(curr_time)
            return

        for neighbor, time_cost in adj[u]:
            new_time = curr_time + time_cost
            if new_time < min_time[neighbor]:
                min_time[neighbor] = new_time
                heapq.heappush(pq, (new_time, neighbor))

    if min_time[destination] == float('inf'):
        print("-1")
    else:
        print(min_time[destination])

if __name__ == "__main__":
    solve()