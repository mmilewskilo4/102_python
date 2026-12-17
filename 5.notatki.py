#input do tablicy z klawiatury - liczby

# Scenariusz 1: Liczby wpisywane jedna pod drugą (Enter po każdej)
n = int(input("Ile liczb chcesz podać? "))
tab = []  # Tworzymy pustą listę

for _ in range(n):  # Podłoga '_' oznacza: nie używam tej zmiennej licznika wewnątrz pętli
    liczba = int(input("Podaj liczbę: "))
    tab.append(liczba)

print(tab)

# Scenariusz 2: Wiele liczb w jednej linii (oddzielonych spacją)
# Wersja idiomatyczna (standard w Pythonie i na maturze CKE):
tab = [int(x) for x in input("Podaj liczby po spacji: ").split()]

print(tab)

# Scenariusz 3: Wpisywanie do skutku (np. dopóki użytkownik nie wpisze 0 lub koniec)

tab = []
while True:
    tekst = input("Podaj liczbę (lub 'koniec'): ")
    if tekst == "koniec":
        break
    tab.append(int(tekst))

print(f"Wczytano {len(tab)} elementów: {tab}")