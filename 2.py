# Lekcja 1
# Komentarze
# Instruckcja warunkowa
#

a=int(input("Podaj a"))
b=int(input("Podaj b"))
c=int(input("Podaj c"))

if a>b:
    if a>c:
        print(a)
    else:
        print(c)
elif b>c:
    print(b)
else:
    print(c)

