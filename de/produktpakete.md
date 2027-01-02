---
layout: default
lang: de
title: Produktpakete
description: Was die Produktpakete in Miska sind, woher ihre Daten kommen und wo alle sie herunterladen können.
permalink: /de/produktpakete/
alternate: /product-packs/
alternate_cs: /cs/balicky-vyrobku/
---

# Produktpakete

Miska findet verpackte Produkte in der Suche und per Barcode auch ohne Verbindung. Sie liegen in einem **Produktpaket**, einer Liste der Produkte, die in einem Land verkauft werden. Die App lädt es auf das Handy und aktualisiert es einmal pro Woche. Länder kannst du in der App unter **Einstellungen → Daten und Datenschutz → Produktpakete** hinzufügen und entfernen.

## Woher die Daten kommen

Die Pakete erstellen wir aus [Open Food Facts](https://world.openfoodfacts.org), einer offenen Datenbank für Lebensmittel, an der Freiwillige aus der ganzen Welt mitarbeiten. Für jedes Land wählen wir daraus die Produkte, die einen Namen, einen Barcode, Energie, Eiweiß, Fett und Kohlenhydrate haben, und lassen die weg, deren Werte nicht zusammenpassen. Wenn es in einem Land zu viele sind, behalten wir die am häufigsten gescannten.

Für jedes Produkt enthält das Paket den Barcode, den Namen, die Marke, die Packungsgröße, die Nährwerte pro 100 g, die Portionsgröße und die Zahl der Scans. Über dich oder andere, die Miska nutzen, steht nichts darin.

Die Werte können falsch oder veraltet sein, und Open Food Facts garantiert nicht, dass sie genau und vollständig sind. Schau im Zweifel auf das Etikett. Ein Produkt kannst du direkt bei [Open Food Facts](https://world.openfoodfacts.org) korrigieren; die Korrektur kommt mit einer der nächsten Aktualisierungen in Miska an.

## Lizenz

Open Food Facts stellt seine Datenbank unter der [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/) bereit. Die Produktpakete entstehen daraus, deshalb stellen wir sie allen **unter derselben Lizenz** zur Verfügung. Du darfst sie nutzen, weitergeben und verändern, auch kommerziell, wenn du Open Food Facts als Quelle nennst und eine aus den Paketen erstellte Datenbank unter derselben Lizenz anbietest.

## Herunterladen

Dieser Teil ist für alle, die mit den Daten arbeiten möchten. In der App wird alles automatisch heruntergeladen.

- **[Liste der Pakete (manifest.json)](https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/manifest.json)**: die aktuelle Version, die Lizenz und für jedes Land der Dateiname, die Zahl der Produkte, die Größe und die Prüfsumme.
- **Das Paket eines Landes** findest du unter der Adresse unten, wenn du am Ende den Namen aus dem Feld `file` der Liste anfügst:

```
https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/
```

Die Pakete sind mit gzip komprimierte JSON-Dateien. Die Reihenfolge der Werte jedes Produkts gibt das Feld `fields` am Anfang der Datei an. Eine neue Version erscheint meist jede Woche, und mit ihr ändern sich die Dateinamen; beginne also immer mit der Liste.

Fragen zu den Paketen: [support@ramoo.cz](mailto:support@ramoo.cz).
