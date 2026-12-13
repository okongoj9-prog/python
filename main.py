import random

random.seed(0)

def move(field, action):
    if field == 2 and action == 1:
        return 7, 3
    if field == 9:
        return 7, 3
    if field == 5:
        return 6, 10
    return field + 1, 0

def drive(choose):
    field, score = 0, 0
    for step in range(30):
        field, reward = move(field, choose(field))
        score += reward
        if field == 6:
            return score, "finished"
    return score, "never finished"

Q = [[0, 0] for _ in range(10)]

def best(field):
    return Q[field].index(max(Q[field]))

for race in range(500):
    field = 0
    for step in range(30):
        action = best(field)
        if random.random() < 0.2:
            action = random.randint(0, 1)
        new, reward = move(field, action)
        future = 0 if new == 6 else max(Q[new])
        target = reward + 0.95 * future
        old = Q[field][action]
        Q[field] [action] += 0.5 * (target - old)
        field = new
        if field == 6:
            break

print("human:", *drive(lambda field: 0))
print("AI:", *drive(best))
print("fork:", [round(q, 1) for q in Q[2]])
