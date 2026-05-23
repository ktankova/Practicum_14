def count_potom(name, children):
    if name not in children:
        return 0

    result = 0
    for child in children[name]:
        result += 1 + count_potom(child, children)

    return result

N = int(input())

children = {}

for s in range(N):
    parent, child = input().split()

    if parent not in children:
        children[parent] = []
    children[parent].append(child)

name = input()

print(count_potom(name, children))