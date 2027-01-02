---
layout: default
lang: en
title: Product packs
description: What the product packs in Miska are, where their data comes from, and where anyone can download them.
permalink: /product-packs/
alternate: /cs/balicky-vyrobku/
alternate_sk: /sk/balicky-vyrobkov/
alternate_pl: /pl/pakiety-produktow/
alternate_de: /de/produktpakete/
---

# Product packs

Miska finds packaged products in the search and by barcode even without a connection. It keeps them in a **product pack**: a list of the products sold in one country, which the app downloads to your phone and updates once a week. You can add or remove countries in the app under **Settings → Data and privacy → Product packs**.

## Where the data comes from

The packs are made from [Open Food Facts](https://world.openfoodfacts.org), an open database of food products built by its contributors around the world. From its data we choose, for each country, the products that have a name, a barcode, energy, protein, fat and carbohydrates, and leave out those whose values do not add up. If a country has too many, we keep the ones people scan most.

A pack holds, for each product, its barcode, name, brand, package size, nutrition values per 100 g, serving size and how often it was scanned. It holds nothing about you or other users of Miska.

The values can be wrong or out of date, and Open Food Facts gives no warranty that they are accurate or complete. When in doubt, check the label on the package. You can correct a product directly at [Open Food Facts](https://world.openfoodfacts.org), and the correction reaches Miska with a later update.

## Licence

Open Food Facts shares its database under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The product packs are made from it, so we offer them to everyone **under the same licence**. You may use, share and change them, also commercially, as long as you credit Open Food Facts and share a database made from them under the same licence.

## Download

This part is for people who want to work with the data. In the app, everything downloads by itself.

- **[List of the packs (manifest.json)](https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/manifest.json)**: the current version, the licence, and the file name, number of products, size and checksum for every country.
- **A country's pack** is at the address below, with the name from `file` in the list at the end:

```
https://bpviscxkydijzsbgxwoc.supabase.co/storage/v1/object/public/product-packs/v1/
```

The packs are JSON files compressed with gzip. The order of the values in each product is in `fields` at the start of the file. A new version usually comes out every week, and file names change with it, so always start from the list.

Questions about the packs: [support@ramoo.cz](mailto:support@ramoo.cz).
