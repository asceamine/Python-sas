duree_secondes = int(input("Durée en secondes : "))

duree_heures = duree_secondes // 3600

reste = duree_secondes % 3600

duree_minutes = reste // 60

seconds = reste % 60



print(f"{duree_heures} h {duree_minutes:02d} min {seconds:02d} s")





