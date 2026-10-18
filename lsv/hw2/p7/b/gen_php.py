# gen_php.py — usage: python3 gen_php.py m n > php_m_n.cnf
import sys
from itertools import combinations

m, n = int(sys.argv[1]), int(sys.argv[2])
v = lambda i, j: (i - 1) * n + j          # p_ij -> 1..m*n

cls = []
for i in range(1, m + 1):                  # 每隻鴿子至少一個洞
    cls.append([v(i, j) for j in range(1, n + 1)])
for i in range(1, m + 1):                  # 每隻鴿子最多一個洞
    for j, l in combinations(range(1, n + 1), 2):
        cls.append([-v(i, j), -v(i, l)])
for j in range(1, n + 1):                  # 每個洞最多一隻鴿子
    for i, k in combinations(range(1, m + 1), 2):
        cls.append([-v(i, j), -v(k, j)])

print(f"c PHP m={m} n={n}")
print(f"p cnf {m * n} {len(cls)}")
for c in cls:
    print(" ".join(map(str, c)), 0)