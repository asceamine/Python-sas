'''
# exercice 1

# because this isn't a return statement, just a print() statement that just print the value on the screen.



# exercice 2

def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 9
assert double(-1) == -2
print("tout va bien")

'''
# exercice 3


def mention_d_une_note(note):
    if note < 0 or note > 20:
        return "Note invalide"
    elif note < 10:
        return "Non admis"
    elif note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    else:
        return "Passable"

note = float(input("Note sur 20 : "))
print(mention_d_une_note(note))