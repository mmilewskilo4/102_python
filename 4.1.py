### liczby pierwsze
def liczba_pierwsza(liczba):

    i=2
    while True:
        if liczba%i==0:
            print("jest zlozona")
            break
        if(liczba==i+1):
            print("jest pierwsza")
            break
        i+=1

### liczby pierwsze od n do m

liczba_pierwsza(liczba=int(input("Enter a number: ")))

