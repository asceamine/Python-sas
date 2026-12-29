
note = float(input("Note sur 20 :"))

if note <= 0 or note > 20 :
    print("Note invalide")

elif note < 10 :
    print("Non admis")

elif note >= 16 :
    print("Trés bien")

elif note >= 14 :
    print("Bien")

elif note >= 12 :
    print("Asser bien")

else : 
    print ("passable")