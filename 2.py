# Lekcja 1
# Komentarze
# Instruckcja warunkowa
#

a=int(input("Podaj a"))
b=int(input("Podaj b"))
c=int(input("Podaj c"))

###########max 3##################
if a>b:
    if a>c:
        print(a)
    else:
        print(c)
elif b>c:
    print(b)
else:
    print(c)

d=int(input("Podaj d"))
##################max 4########################
if a>b:
    if a>c:
        if a>d: print(a)
        else: print(c)



#############################################