

volume = float(input("Volume en m³ :"))

if volume < 0 :
    print("Erreur si le volume est négatif.")

elif volume <= 6 :
    print(f"À payer {volume * 2 :.2f} DH")

elif  volume <= 20 :
   print(f"À payer {(6 * 2) + ((volume - 6) * 5):.2f} DH")


else : 
    print(f"À payer {(6 * 2) + (14 * 5) + ((volume - 20 ) * 8):.2f} DH")
    
