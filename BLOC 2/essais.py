# Question 1


num = int(input("entree le nombre :"))

if num % 2 == 0 :
    print("le numbre et pair")

else:
    print("le nombre et impair")

# Question 2

age = 19
if age >= 18:
    print("majeur")
else:
    print("mineur")


# Question 3

note = 16
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")


# Question 4

note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)