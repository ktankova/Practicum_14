stroka = input()

slova = stroka.split()

chastota = {}

for slovo in slova:
    if slovo in chastota:
        chastota[slovo] += 1
    else:
        chastota[slovo] = 1

otsort = sorted(chastota.keys(), key=chastota.get, reverse=True)

for slovo in otsort:
     print(slovo)