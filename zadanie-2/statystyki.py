"""Statystyka listy liczb podanych jako argumenty programu."""

import sys


def statystyki(liczby: list[float]) -> tuple[float, float, float, float, float]:
    """Zwraca minimum, maksimum, sumę, średnią i medianę."""
    if not liczby:
        raise ValueError("lista liczb jest pusta")

    suma = sum(liczby)
    srednia = suma / len(liczby)

    posortowane = sorted(liczby)
    srodek = len(posortowane) // 2
    if len(posortowane) % 2 == 1:
        mediana = posortowane[srodek]
    else:
        mediana = (posortowane[srodek - 1] + posortowane[srodek]) / 2

    return min(liczby), max(liczby), suma, srednia, mediana


def main() -> int:
    """Czyta liczby z argumentów, wypisuje tabelę i zwraca kod wyjścia."""
    try:
        liczby = [float(tekst) for tekst in sys.argv[1:]]
    except ValueError:
        print("Błąd: każdy argument musi być liczbą", file=sys.stderr)
        return 1

    try:
        wyniki = statystyki(liczby)
    except ValueError as blad:
        print(f"Błąd: {blad}", file=sys.stderr)
        return 1

    nazwy = ("minimum", "maksimum", "suma", "średnia", "mediana")
    for nazwa, wartosc in zip(nazwy, wyniki, strict=True):
        print(f"{nazwa:<10}{wartosc:>10.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
