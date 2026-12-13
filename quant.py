
import math
from math import sinh,sqrt
def impact(order, volume, vol, y=1.0):
    return y * vol * sqrt(order / volume)

def walk_book(asks, shares):
    cost = 0
    for price, size in asks:
        take = min(size, shares)
        cost += take * price
        shares -= take
    return cost

def almgren_chriss(q, n, k):
    s =[sinh(k - t) for t in range(n, -1, -1)]
    return [q * x /s[0] for x in s]

def vmap(q, volumes):
    return [q * v / sum(volumes) for v in volumes]


