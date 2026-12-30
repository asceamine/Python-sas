
hauteur = int(input("Hauteur : "))

i = 0

for i in range(1,hauteur + 1):
    et = 2 * i - 1
    sp = " " * (hauteur - i)
    print(sp,"*" * et)


