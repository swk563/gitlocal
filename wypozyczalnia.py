import datetime


ksiazki = {
    "fantasy": ["Władca Pierścieni", "Harry Potter", "Eragon"],
    "thriller": ["Kod Leonarda da Vinci", "Milczenie owiec", "Dziewczyna z pociągu"]
}

filmy = {
    "akcja": ["John Wick", "Avengers", "Mad Max"],
    "komedia": ["Kevin sam w domu", "Jumanji", "Superbad"]
}


def wypozycz(item_type, items):
    print(f"\n=== Wypożyczanie {item_type} ===")
    gatunek = input(f"Wybierz gatunek ({', '.join(items.keys())}): ").strip().lower()
    if gatunek not in items:
        print("Nie ma takiego gatunku.")
        return

    print("\nDostępne tytuły:")
    for i, tytul in enumerate(items[gatunek], start=1):
        print(f"{i}. {tytul}")

    wybor = input("Wybierz numer tytułu: ").strip()
    if not wybor.isdi1git() or int(wybor) < 1 or int(wybor) > len(items[gatunek]):
        print("Niepoprawny wybór.")
        return

    wybrany = items[gatunek][int(wybor) - 1]
    termin = datetime.date.today() + datetime.timedelta(weeks=2)
    print(f"\nWypożyczyłeś {item_type} '{wybrany}'. Termin zwrotu: {termin}.")


def main():
    while True:
        print("\n=== Wypożyczalnia ===")
        print("1. Książki")
        print("2. Filmy")
        print("3. Wyjdź")

        wybor = input("Co chcesz wypożyczyć? ").strip()
        if wybor == "1":
            wypozycz("książkę", ksiazki)
        elif wybor == "2":
            wypozycz("film", filmy)
        elif wybor == "3":
            print("Do zobaczenia!")
            break
        else:
            print("Niepoprawny wybór.")

if __name__ == "__main__":
    main()