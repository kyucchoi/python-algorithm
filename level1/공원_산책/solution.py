def solution(park, routes):
    H, W = len(park), len(park[0])
    
    for r in range(H):
        for c in range(W):
            if park[r][c] == 'S':
                y, x = r, c
    
    move = {
        'N': (-1, 0),
        'S': (1, 0),
        'W': (0, -1),
        'E': (0, 1)
        }
    
    for route in routes:
        op, n = route.split()
        dy, dx = move[op]
        ny, nx = y, x
        ok = True
        
        for _ in range(int(n)):
            ny += dy
            nx += dx

            if not (0 <= ny < H and 0 <= nx < W) or park[ny][nx] == 'X':
                ok = False
                break
        
        if ok:
            y, x = ny, nx
    
    return [y, x]