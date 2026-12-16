n = int(input("Ile liczb chcesz podać? "))
tab = []  # Tworzymy pustą listę

for _ in range(n):  # Podłoga '_' oznacza: nie używam tej zmiennej licznika wewnątrz pętli
    liczba = int(input("Podaj liczbę: "))
    tab.append(liczba)

print(tab)

