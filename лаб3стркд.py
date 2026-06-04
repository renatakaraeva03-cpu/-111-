import time
from collections import deque

print("КАРАЕВА РЕНАТА МАРАТОВНА")
print("РПИа-090304-о25")

N_BOARD = 8
KNT_MOVES = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]

def to_coords(pos):
    return int(pos[1])-1, ord(pos[0].upper())-ord('A')

def is_valid(r, c):
    return 0 <= r < N_BOARD and 0 <= c < N_BOARD

class ArrayQueue:
    def __init__(self):
        self.arr = []
    def push(self, x):
        self.arr.append(x)
    def pop(self):
        return self.arr.pop(0)
    def empty(self):
        return len(self.arr) == 0

class Node:
    def __init__(self, v):
        self.v = v
        self.n = None

class LinkedListQueue:
    def __init__(self):
        self.h = None
        self.t = None
    def push(self, x):
        n = Node(x)
        if self.t:
            self.t.n = n
        else:
            self.h = self.t = n
        self.t = n
    def pop(self):
        v = self.h.v
        self.h = self.h.n
        if not self.h:
            self.t = None
        return v
    def empty(self):
        return not self.h

class DequeQueue:
    def __init__(self):
        self.q = deque()
    def push(self, x):
        self.q.append(x)
    def pop(self):
        return self.q.popleft()
    def empty(self):
        return len(self.q) == 0

def bfs(start, end, qcls):
    sr, sc = to_coords(start)
    er, ec = to_coords(end)
    if sr == er and sc == ec:
        return 0
    vis = [[False]*N_BOARD for _ in range(N_BOARD)]
    q = qcls()
    vis[sr][sc] = True
    q.push((sr, sc, 0))
    while not q.empty():
        r, c, d = q.pop()
        for dr, dc in KNT_MOVES:
            nr, nc = r+dr, c+dc
            if is_valid(nr, nc) and not vis[nr][nc]:
                if nr == er and nc == ec:
                    return d+1
                vis[nr][nc] = True
                q.push((nr, nc, d+1))
    return -1

def test(start, end, impls, reps=1000):
    res = []
    for nm, cls in impls:
        t0 = time.perf_counter()
        for _ in range(reps):
            bfs(start, end, cls)
        t1 = time.perf_counter()
        mv = bfs(start, end, cls)
        res.append((nm, (t1-t0)/reps*1e6, mv))
    return res

impls = [
    ("Массив", ArrayQueue),
    ("Список", LinkedListQueue),
    ("deque", DequeQueue)
]

cases = [("A1","H8"),("A1","B2"),("A1","C3"),("E5","E5"),("A1","H1")]

for s,e in cases:
    print(f"\n{s} -> {e}:")
    for nm,t,mv in test(s,e,impls):
        print(f"  {nm:15} {mv} ходов {t:6.2f} мкс")

print("\nТест производительности A1->H8 (1000 запусков):")
res = test("A1","H8",impls)
for nm,t,mv in res:
    print(f"  {nm:15} {t:6.2f} мкс")
fast = min(res,key=lambda x:x[1])
slow = max(res,key=lambda x:x[1])
print(f"\nБыстрее: {fast[0]}, медленнее: {slow[0]}, разница: {slow[1]/fast[1]:.2f}x")


