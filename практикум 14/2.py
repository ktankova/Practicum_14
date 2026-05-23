N = int(input())

slovar = {}

for s in range(N):
    stroka = input()
    rus, angl = stroka.split()
    slovar[rus] = angl

fraza = input()

slova = fraza.split()

perevod = []

for slovo in slova:
    if slovo in slovar:
        perevod.append(slovar[slovo])
    else:
        perevod.append(slovo)

print(' '.join(perevod))