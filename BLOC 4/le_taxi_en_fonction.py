
def taxi (cm,heure):

    if (heure > 0 and heure <= 23) and cm > 0 :

        if heure < 6 or heure >= 20 :
            return cm * 1.5 

        else :
            return cm

    else :
        return "Erreur et ne calcule rien."

assert taxi (10, 19) == 10
assert taxi (10, 20) == 15.0
assert taxi (10, 5) == 15.0



