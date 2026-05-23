N = int(input())

antonyms = {}

for s in range(N):
    slovo1, slovo2 = input().split()
    antonyms[slovo1] = slovo2
    antonyms[slovo2] = slovo1

slovo = input()

if slovo in antonyms:
    print(antonyms[slovo])
else:
    print(slovo)