---
layout: default
lang: sk
title: Balíčky výrobkov
description: Čo sú balíčky výrobkov v Miske, odkiaľ majú údaje a kde si ich môže ktokoľvek stiahnuť.
permalink: /sk/balicky-vyrobkov/
alternate: /product-packs/
alternate_cs: /cs/balicky-vyrobku/
---

# Balíčky výrobkov

Miska nájde balené výrobky vo vyhľadávaní aj podľa čiarového kódu aj bez pripojenia. Má ich uložené v **balíčku výrobkov**, čo je zoznam výrobkov predávaných v jednej krajine. Aplikácia si ho stiahne do telefónu a raz týždenne ho aktualizuje. Krajiny môžete pridať alebo odobrať v aplikácii v **Nastaveniach → Údaje a súkromie → Balíčky výrobkov**.

## Odkiaľ údaje sú

Balíčky vytvárame z [Open Food Facts](https://world.openfoodfacts.org), otvorenej databázy potravín, ktorú tvoria prispievatelia z celého sveta. Pre každú krajinu z nej vyberáme výrobky, ktoré majú názov, čiarový kód, energiu, bielkoviny, tuky a sacharidy, a vynechávame tie, ktorým hodnoty nesedia. Keď je ich v niektorej krajine príliš veľa, necháme tie, ktoré ľudia skenujú najčastejšie.

Pri každom výrobku je v balíčku čiarový kód, názov, značka, veľkosť balenia, nutričné hodnoty na 100 g, veľkosť porcie a počet naskenovaní. O vás ani o iných používateľoch Misky v ňom nie je nič.

Hodnoty môžu byť chybné alebo zastarané a Open Food Facts nezaručuje, že sú presné a úplné. V prípade pochybností sa pozrite na etiketu. Výrobok môžete opraviť priamo na [Open Food Facts](https://world.openfoodfacts.org) a oprava sa do Misky dostane s niektorou z ďalších aktualizácií.

## Licencia

Open Food Facts zdieľa svoju databázu pod licenciou [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Balíčky výrobkov sú vytvorené z nej, a preto ich všetkým ponúkame **pod rovnakou licenciou**. Môžete ich používať, zdieľať aj upravovať, a to aj komerčne, ak uvediete Open Food Facts ako zdroj a databázu, ktorú z nich vytvoríte, budete zdieľať pod rovnakou licenciou.

## Na stiahnutie

Táto časť je pre tých, ktorí chcú s údajmi pracovať. V aplikácii sa všetko sťahuje samo.

- **[Zoznam balíčkov (manifest.json)](https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/manifest.json)**: aktuálna verzia, licencia a pre každú krajinu názov súboru, počet výrobkov, veľkosť a kontrolný súčet.
- **Balíček jednej krajiny** nájdete na adrese nižšie, keď na jej koniec doplníte názov z položky `file` v zozname:

```
https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/
```

Balíčky sú súbory JSON skomprimované pomocou gzip. Poradie hodnôt pri každom výrobku je uvedené v položke `fields` na začiatku súboru. Nová verzia vychádza zvyčajne každý týždeň a názvy súborov sa s ňou menia, preto vždy začnite zoznamom.

Otázky k balíčkom: [support@ramoo.cz](mailto:support@ramoo.cz).
