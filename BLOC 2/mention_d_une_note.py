note = float(input("Note sur 20 :"))

if note < 0 or note > 20:
    print("Note invalide")

elif note < 10:
    print("Non admis")

elif note >= 16:
    print("très bien")

elif note >= 14:
    print("bien")

elif note >= 12:
    print("assez bien")

else:
    print("passable")