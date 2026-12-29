
pre = float(input("Premier nombre : "))

deu = float(input("Deuxiéme nombre : "))



if  pre == 0 or deu == 0 :
    print("Produit null")

elif pre < 0 or deu < 0 :

    if pre < 0 and deu < 0 :

        print("Produit positive")

    else :
       print("Produit négative")

else :
    print("Produit positive")
    