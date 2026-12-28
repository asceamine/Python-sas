x = int(input("Monnaie à rendre : "))

print(f"Billets de 50 : {x // 50}")
x = x % 50
print(f"Billets de 20 : {x // 20}")
x = x % 20
print(f"Pièces de 10 : {x // 10}")
x = x % 10
print(f"Pièces de 5 : {x // 5}")
x = x % 5
print(f"Pièces de 2 : {x // 2}")
x = x % 2
print(f"Pièces de 1 : {x}")