
n = int(input("Départ : "))
m = 0
x = 0 
while n != 1:
    if n % 2 == 0 :
      n //= 2
      m +=1

      if x < n :
         x = n
     
    else :
       n = (n * 3) + 1
       m += 1

       if x < n:
         x = n
       
x = x    
print(m, "étapes," " maximum", x)






