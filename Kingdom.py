from collections import deque

def solve(input_data):
    lines = input_data.split('\n')
    idx = 0
    T = int(lines[idx]); idx += 1
    results = []

    for case_num in range(1, T + 1):
        N = int(lines[idx]); idx += 1
        M = int(lines[idx]); idx += 1
        grid = []
        for i in range(N):
            grid.append(lines[idx]); idx += 1

        visited = [[False]*M for _ in range(N)]
        faction_control = {}
        contested = 0

        for r in range(N):
            for c in range(M):
                if grid[r][c] != '#' and not visited[r][c]:
                    # BFS to find region
                    queue = deque([(r, c)])
                    visited[r][c] = True
                    factions_in_region = set()
                    while queue:
                        cr, cc = queue.popleft()
                        ch = grid[cr][cc]
                        if ch.islower():
                            factions_in_region.add(ch)
                        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                            nr, nc = cr+dr, cc+dc
                            if 0 <= nr < N and 0 <= nc < M and not visited[nr][nc] and grid[nr][nc] != '#':
                                visited[nr][nc] = True
                                queue.append((nr, nc))

                    if len(factions_in_region) == 1:
                        f = next(iter(factions_in_region))
                        faction_control[f] = faction_control.get(f, 0) + 1
                    elif len(factions_in_region) > 1:
                        contested += 1

        out = [f"Case {case_num}:"]
        for f in sorted(faction_control.keys()):
            out.append(f"{f} {faction_control[f]}")
        out.append(f"contested {contested}")
        results.append('\n'.join(out))

    return '\n'.join(results)

with open('/mnt/user-data/uploads/input.in', 'r') as f:
    data = f.read()

result = solve(data)
print(result)