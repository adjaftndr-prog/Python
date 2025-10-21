import numpy as np

#question1

def distance_table(x1, y1, x2, y2):
    d = np.sqrt((x1-x2)**2 + (y1-y2)**2)
    return d
print(distance_table(0, 1, 0, 3))

#question2
def distance_bord(x1, y1, R):
    d = R - np.sqrt((x1)**2 + (y1)**2)
    return d

print(distance_bord(0, 1, 3))

#question3
import random

def table_alea(R):
    r = random.uniform(0, R)
    O = random.uniform(0, 2*np.pi)
    x1 = r*np.cos(O)
    y1 = r*np.sin(O)
    return x1,y1

print(table_alea(5))

#question4
def ntable_alea(N, R):
    l = []
    while len(l) < N:
        r = random.uniform(0, R)
        O = random.uniform(0, 2*np.pi)
        x1 = r*np.cos(O)
        y1 = r*np.sin(O)
        if [x1,y1] not in l:
            l.append([x1,y1])
    return l

print(ntable_alea(4, 5))

#question5
def table_proche(x1, y1, list_tables, R):
    N = len(list_tables)
    min = R
    j=-1
    for i in range (N):
        x, y = list_tables[i]
        if min > distance_table(x1, y1, x, y):
            min = distance_table(x1, y1, x, y)
            if min < distance_bord(x1, y1, R):
                j = i 
    return j

print(table_proche(0, 2, [[0, 1], [1,0], [2,0], [-1,0]], 3))

#question6
def distance_table_alea(N, R):
    min1 = R 
    min2 = R
    for x, y in ntable_alea(N, R):
        for j in table_proche(x, y, ntable_alea, R):
            x1, y1 = ntable_alea[j]
            if distance_table(x, y, x1, y1) < min1:
                min1 = distance_table(x, y, x1, y1)

                # cout
                # dijkstra: probleme du plus court chemin
                # le voyageur de commerce: visiter tous les points en minimisant la distance
                # cycle eulerien c'est verifie ssi
                #

