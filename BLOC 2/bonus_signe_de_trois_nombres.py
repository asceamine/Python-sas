a = float(input("a : "))

b = float(input("b : "))

c = float(input("c : "))

if  a == 0 or b == 0 or c == 0:
    print("Produit null")

elif (a > 0 and b > 0 and c > 0) or (a < 0 and b < 0 and c > 0 ) or (a < 0 and c < 0 and b > 0) or (c < 0 and b < 0 and a > 0) :

    print("Produit positive")


else :
    print("Produit Négative")
