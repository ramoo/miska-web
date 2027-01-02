---
layout: default
lang: cs
title: Balíčky výrobků
description: Co jsou balíčky výrobků v Misce, odkud mají data a kde si je může kdokoli stáhnout.
permalink: /cs/balicky-vyrobku/
alternate: /product-packs/
alternate_sk: /sk/balicky-vyrobkov/
alternate_pl: /pl/pakiety-produktow/
alternate_de: /de/produktpakete/
---

# Balíčky výrobků

Miska najde balené výrobky ve vyhledávání i podle čárového kódu také bez připojení. Má je uložené v **balíčku výrobků**, což je seznam výrobků prodávaných v jedné zemi. Aplikace si ho stáhne do telefonu a jednou týdně ho aktualizuje. Země můžete přidat nebo odebrat v aplikaci v **Nastavení → Data a soukromí → Balíčky výrobků**.

## Odkud data jsou

Balíčky vytváříme z [Open Food Facts](https://world.openfoodfacts.org), otevřené databáze potravin, kterou tvoří přispěvatelé z celého světa. Pro každou zemi z ní vybíráme výrobky, které mají název, čárový kód, energii, bílkoviny, tuky a sacharidy, a vynecháváme ty, kterým hodnoty nesedí. Když je jich v některé zemi příliš mnoho, necháme ty, které lidé skenují nejčastěji.

U každého výrobku je v balíčku čárový kód, název, značka, velikost balení, nutriční hodnoty na 100 g, velikost porce a počet naskenování. O vás ani o jiných uživatelích Misky v něm není nic.

Hodnoty mohou být chybné nebo zastaralé a Open Food Facts nezaručuje, že jsou přesné a úplné. V případě pochyb se podívejte na etiketu. Výrobek můžete opravit přímo na [Open Food Facts](https://world.openfoodfacts.org) a oprava se do Misky dostane s některou z dalších aktualizací.

## Licence

Open Food Facts sdílí svou databázi pod licencí [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Balíčky výrobků jsou vytvořené z ní, a proto je všem nabízíme **pod stejnou licencí**. Můžete je používat, sdílet i upravovat, a to i komerčně, pokud uvedete Open Food Facts jako zdroj a databázi, kterou z nich vytvoříte, budete sdílet pod stejnou licencí.

## Ke stažení

Tato část je pro ty, kdo chtějí s daty pracovat. V aplikaci se vše stahuje samo.

- **[Seznam balíčků (manifest.json)](https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/manifest.json)**: aktuální verze, licence a pro každou zemi název souboru, počet výrobků, velikost a kontrolní součet.
- **Balíček jedné země** najdete na adrese níže, když na její konec doplníte název z položky `file` v seznamu:

```
https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/
```

Balíčky jsou soubory JSON zkomprimované pomocí gzip. Pořadí hodnot u každého výrobku je uvedené v položce `fields` na začátku souboru. Nová verze vychází obvykle každý týden a názvy souborů se s ní mění, proto vždy začněte seznamem.

Dotazy k balíčkům: [support@ramoo.cz](mailto:support@ramoo.cz).
