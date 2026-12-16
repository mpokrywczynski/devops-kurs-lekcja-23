"""Kalkulator BMI: pyta o wagę i wzrost, podaje BMI i kategorię według WHO."""

import sys


def kategoria_bmi(bmi: float) -> str:
    """Zwraca kategorię dla podanego BMI."""
    if bmi < 18.5:
        return "niedowaga"
    elif bmi < 25:
        return "waga prawidłowa"
    elif bmi < 30:
        return "nadwaga"
    else:
        return "otyłość"


def main() -> int:
    """Wczytuje dane, wypisuje wynik i zwraca kod wyjścia."""
    try:
        waga = float(input("Waga w kg: "))
        wzrost_cm = float(input("Wzrost w cm: "))
    except ValueError:
        print("Błąd: podaj liczbę, np. 72.5", file=sys.stderr)
        return 1

    if waga <= 0 or wzrost_cm <= 0:
        print("Błąd: waga i wzrost muszą być większe od zera", file=sys.stderr)
        return 1

    wzrost_m = wzrost_cm / 100
    bmi = waga / wzrost_m**2
    print(f"BMI: {bmi:.2f} - {kategoria_bmi(bmi)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
