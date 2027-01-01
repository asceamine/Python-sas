
def et_premier (n):
    x =  2
    while x < n :
       
        if n % x == 0  :
            return False
        
        x += 1
    return True

print(et_premier(91))


def calculation_total (price, discount=0, fees=5):
    discount = (price * discount) / 100

    return price - discount + fees

print(calculation_total(100,10))