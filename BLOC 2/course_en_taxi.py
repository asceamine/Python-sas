# variable le prix au compteur

cm = float(input("Prix au comptuer :"))

heure = int(input("Heure (0 à 23) :"))

# conditin de un nombre entier de 0 à 23

if (heure > 0 and heure <= 23) and cm > 0 :

    if heure < 6 or heure >= 20 :
        print(f"À payer : {cm * 1.5 :.2f} DH" )

    else :
        print(f"À payer : {cm:.2f} DH") 

else :
    print("Erreur et ne calcule rien.")


      
