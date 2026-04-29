def solve(input_data):
    lines = input_data.split('\n')
    idx = 0
    T = int(lines[idx]); idx += 1
    results = []
    
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    
    for c in range(1, T + 1):
        N = int(lines[idx]); idx += 1
        M = int(lines[idx]); idx += 1
        grid = []
        for i in range(N):
            grid.append(lines[idx]); idx += 1
        W = lines[idx]; idx += 1
        
        count = 0
        wlen = len(W)
        for r in range(N):
            for col in range(M):
                for dr, dc in directions:
                    er = r + dr * (wlen - 1)
                    ec = col + dc * (wlen - 1)
                    if er < 0 or er >= N or ec < 0 or ec >= M:
                        continue
                    match = True
                    for k in range(wlen):
                        if grid[r + dr*k][col + dc*k] != W[k]:
                            match = False
                            break
                    if match:
                        count += 1
        results.append(f"Case {c}: {count}")
    
    return '\n'.join(results)

with open('/mnt/user-data/uploads/input__2_.in', 'r') as f:
    data = f.read()

result = solve(data)
print(result)