article = input("entree le nom de article : ")

prix = float(input("entree le prix : "))

quantité = int(input("entree le quantité : "))

remise = int(input("entree le remise en % : "))


print(f"Article : {article}")

print(f"Prix : {prix}")

print(f"Quantité : {quantité}")

print(f"Remise en % : {remise}")

print(f"{quantité} * {article}")

# calcule le total

total = prix * quantité

print(f"Total : {total:.2f} DH")

# calcule la remise

remise = (total * remise)/100

print(f"Remise : {remise:.2f} DH")

# calcule payer

payer = total - remise

print (f"À payer : {payer:.2f}")


