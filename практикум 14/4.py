N = int(input())

forma = {}

for s in range(N):
    stroka = input()
    slova = stroka.split()
    forma_kluch = slova[0]
    for predmet in slova[1:]:
        forma[predmet] = forma_kluch

predmet = input()

if predmet in forma:
    print(forma[predmet])
else:
    print(predmet)