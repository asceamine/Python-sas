# exercice 1

total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)



# exercice 2
'''
n = 1
while n <= 3:

If we don't write n = n + 1 inside the while loop, an infinite loop will happen.

print("n à la sortie :", n)

'''
# exercice 3

for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)


# Exercice 4

while True:
    n = input("Entreé un mot :")
    if n == "stop":
        break
print(n)