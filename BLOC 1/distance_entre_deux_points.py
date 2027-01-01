import math

x1 = float(input("entrée x1 : "))

y1 = float(input("entrée y1 : "))

x2 = float(input("entrée x2 : "))

y2 = float(input("entrée y2 : "))

distanse = math.sqrt((x2-x1)**2 + (y2-y1)**2)

print(f" la distanse est : {distanse:.2f} ")