# F1_prime — silnik Analizy Widmowej Geometrii Liczb Pierwszych (AWGLP)

F1_prime to silnik do badania liczb pierwszych w duchu **Analizy Widmowej Geometrii Liczb Pierwszych (AWGLP)**.

Projekt obejmuje:

- obliczanie widma liczb pierwszych (Δ, Δ²),
- budowanie lokalnego kontekstu widmowego,
- klasyfikację faz (T/L/C/R/V),
- wykrywanie tuneli, turbulencji i pustek widmowych,
- lokalną predykcję kolejnych liczb pierwszych,
- interaktywny kokpit wizualizacyjny (UI live).

Repozytorium podzielone jest na warstwy:

- `f1_prime.core` — arytmetyka i logika podstawowa,
- `f1_prime.awglp` — operatory i dynamika AWGLP,
- `f1_prime.runtime` — pipeline i runtime,
- `f1_prime.ui` — kokpit / dashboard,
- `f1_prime.io` — wejście/wyjście (pliki, JSON-y),
- `f1_prime.experiments` — eksperymenty (np. AWGLP ↔ RH),
- `f1_prime.utils` — narzędzia pomocnicze.

Dokumentacja teoretyczna (Manifest, Aksjomaty, Metateoria) znajduje się w katalogu `docs/`.
