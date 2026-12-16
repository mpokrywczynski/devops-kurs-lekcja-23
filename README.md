# Lekcja 23 – Python dla DevOps, cz. 1

| Zadanie | Plik | Co robi |
|---|---|---|
| 1 – kalkulator BMI | `zadanie-1/bmi.py` | pyta o wagę i wzrost, podaje BMI i kategorię |
| 2 – statystyka listy | `zadanie-2/statystyki.py` | liczy minimum, maksimum, sumę, średnią i medianę |

## Uruchomienie

```bash
python3 zadanie-1/bmi.py
python3 zadanie-2/statystyki.py 3 1 4 1 5 9 2
```

Programy używają tylko biblioteki standardowej (Python 3.10 lub nowszy).

## Sprawdzenie kodu

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ruff check .
ruff format --check .
```
