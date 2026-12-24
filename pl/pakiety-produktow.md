---
layout: default
lang: pl
title: Pakiety produktów
description: Czym są pakiety produktów w Misce, skąd pochodzą ich dane i gdzie każdy może je pobrać.
permalink: /pl/pakiety-produktow/
alternate: /product-packs/
alternate_cs: /cs/balicky-vyrobku/
---

# Pakiety produktów

Miska znajduje produkty w opakowaniach w wyszukiwaniu i po kodzie kreskowym także bez połączenia. Trzyma je w **pakiecie produktów**, czyli na liście produktów sprzedawanych w jednym kraju. Aplikacja pobiera go na telefon i raz w tygodniu aktualizuje. Kraje możesz dodawać i usuwać w aplikacji w **Ustawieniach → Dane i prywatność → Pakiety produktów**.

## Skąd pochodzą dane

Pakiety tworzymy z [Open Food Facts](https://world.openfoodfacts.org), otwartej bazy produktów spożywczych, którą budują współtwórcy z całego świata. Dla każdego kraju wybieramy z niej produkty, które mają nazwę, kod kreskowy, energię, białko, tłuszcz i węglowodany, i pomijamy te, których wartości się nie zgadzają. Gdy w jakimś kraju jest ich zbyt dużo, zostawiamy te, które ludzie skanują najczęściej.

Dla każdego produktu pakiet zawiera kod kreskowy, nazwę, markę, wielkość opakowania, wartości odżywcze na 100 g, wielkość porcji i liczbę skanowań. Nie ma w nim nic o tobie ani o innych użytkownikach Miski.

Wartości mogą być błędne lub nieaktualne, a Open Food Facts nie gwarantuje, że są dokładne i kompletne. W razie wątpliwości sprawdź etykietę. Produkt możesz poprawić bezpośrednio w [Open Food Facts](https://world.openfoodfacts.org), a poprawka trafi do Miski z jedną z kolejnych aktualizacji.

## Licencja

Open Food Facts udostępnia swoją bazę na licencji [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Pakiety produktów powstają z niej, dlatego udostępniamy je wszystkim **na tej samej licencji**. Możesz ich używać, udostępniać je i zmieniać, także komercyjnie, jeśli podasz Open Food Facts jako źródło, a bazę danych utworzoną z pakietów udostępnisz na tej samej licencji.

## Do pobrania

Ta część jest dla osób, które chcą pracować z danymi. W aplikacji wszystko pobiera się samo.

- **[Lista pakietów (manifest.json)](https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/manifest.json)**: aktualna wersja, licencja oraz dla każdego kraju nazwa pliku, liczba produktów, rozmiar i suma kontrolna.
- **Pakiet jednego kraju** znajdziesz pod adresem poniżej, gdy na jego końcu dopiszesz nazwę z pola `file` na liście:

```
https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/
```

Pakiety to pliki JSON skompresowane programem gzip. Kolejność wartości każdego produktu podaje pole `fields` na początku pliku. Nowa wersja wychodzi zwykle co tydzień, a z nią zmieniają się nazwy plików, więc zawsze zaczynaj od listy.

Pytania o pakiety: [support@ramoo.cz](mailto:support@ramoo.cz).
