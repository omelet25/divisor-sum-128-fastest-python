from math import gcd, prod
from os import environ, listdir
P = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37

def prim(n):
 d = n - 1
 s = (d & -d).bit_length() - 1
 d >>= s
 for a in P:
  x = pow(a, d, n)
  if x % (n - 1) > 1:
   for _ in range(s - 1):
    x = x * x % n
    if x == n - 1:
     break
   else:
    return 0
 return 1

def spl(n):
 for c in range(1, 99):
  y = 2
  r = g = 1
  while g < 2:
   x = y
   for _ in range(r):
    y = (y * y + c) % n
   for k in range(0, r, 32):
    z = y
    q = 1
    for _ in range(min(32, r - k)):
     y = (y * y + c) % n
     q = q * (x - y) % n
    g = gcd(q, n)
    if g > 1:
     break
   r *= 2
  if g == n:
   g = 1
   while g < 2:
    z = (z * z + c) % n
    g = gcd(x - z, n)
  if g < n:
   return g

def sig(n):
 t = []
 s = [n]
 while s:
  m = s.pop()
  for p in P:
   while not m % p:
    t.append(p)
    m //= p
  if m > 1:
   if prim(m):
    t.append(m)
   else:
    d = spl(m)
    s += d, m // d
 return prod((p ** (t.count(p) + 1) - 1) // (p - 1) for p in set(t))

i = environ.get('MAKEFUN_INPUT_DIR') or '/input'
o = environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
f = [x for x in listdir(i) if x.endswith('.in')][0]
v = list(map(int, open(f'{i}/{f}').read().split()))
open(f'{o}/{f[:-3]}.out', 'w').write(
 '\n'.join(map(str, map(sig, v[1:v[0] + 1]))) + '\n')
