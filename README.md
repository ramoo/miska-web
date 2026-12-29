# miska.ramoo.cz

The public website of the Miska app: a presentation home page, the contact, the privacy policy and the terms of use in English and Czech, and the legal pages also in Slovak (Slovakia asks for Slovak in trade with consumers). GitHub Pages builds it with Jekyll from this repository (branch `main`, root folder); there is no build step of our own.

| Page | Address | Source |
|------|---------|--------|
| Home (English) | https://miska.ramoo.cz/ | `index.md` |
| Home (Czech) | https://miska.ramoo.cz/cs/ | `cs/index.md` |
| Privacy policy (English) | https://miska.ramoo.cz/privacy/ | `privacy.md` |
| Privacy policy (Czech) | https://miska.ramoo.cz/cs/soukromi/ | `cs/soukromi.md` |
| Terms of use (English) | https://miska.ramoo.cz/terms/ | `terms.md` |
| Terms of use (Czech) | https://miska.ramoo.cz/cs/podminky/ | `cs/podminky.md` |
| Operator (English) | https://miska.ramoo.cz/operator/ | `operator.md` |
| Operator (Czech) | https://miska.ramoo.cz/cs/provozovatel/ | `cs/provozovatel.md` |
| Privacy policy (Slovak) | https://miska.ramoo.cz/sk/sukromie/ | `sk/sukromie.md` |
| Terms of use (Slovak) | https://miska.ramoo.cz/sk/podmienky/ | `sk/podmienky.md` |
| Operator (Slovak) | https://miska.ramoo.cz/sk/prevadzkovatel/ | `sk/prevadzkovatel.md` |
| Privacy policy (Polish) | https://miska.ramoo.cz/pl/prywatnosc/ | `pl/prywatnosc.md` |
| Terms of use (Polish) | https://miska.ramoo.cz/pl/warunki/ | `pl/warunki.md` |
| Operator (Polish) | https://miska.ramoo.cz/pl/operator/ | `pl/operator.md` |
| Product packs (English) | https://miska.ramoo.cz/product-packs/ | `product-packs.md` |
| Product packs (Czech) | https://miska.ramoo.cz/cs/balicky-vyrobku/ | `cs/balicky-vyrobku.md` |
| Product packs (Slovak) | https://miska.ramoo.cz/sk/balicky-vyrobkov/ | `sk/balicky-vyrobkov.md` |
| Product packs (Polish) | https://miska.ramoo.cz/pl/pakiety-produktow/ | `pl/pakiety-produktow.md` |

The app links to the two privacy policy addresses and the two terms of use addresses (Premium screen; the English one is also in Google Play), so they must not change. The Slovak pages have no home page of their own: their logo leads to the Czech home page, their top bar links to Czech, and the English and Czech legal pages name them only as `hreflang` alternates (`alternate_sk` in the front matter), so the top bar keeps two links on a phone. The Polish pages work the same way, except that their logo leads to the English home page and their top bar links to English (`alternate_pl`).

The operator's details (name, address, IČO, as § 435 of the Czech Civil Code requires) are on the Operator pages, linked from the footer of every page; the footer itself shows only links and the contact e-mail. The privacy policies name the controller separately.

The Product packs pages say what the app's product packs are, credit Open Food Facts and offer the packs for download under the ODbL, as that licence asks for a database made from another one. They link to the public files on the app's production backend, so they change if that address changes (`packsBaseUrl` in `src/foods/productPacks.ts` of the app repository). The app's About screen is to link to them, so their addresses must not change either.

## Home page

Both home pages use `_layouts/home.html` with `assets/home.css`. All their texts are in `_data/home.yml`, one block per language (`cs`, `en`), so a text change or a new language never touches the layout. Pictures are in `assets/home/`: food photos generated with Recraft (each language picks its own in `_data/home.yml`, `hero_photo` and `dish_photos`: Czech dishes on the Czech page, international ones on the English page, which is the page for every other country), and app screenshots per language in `assets/home/cs/` and `assets/home/en/` (Home light and dark, Add meal, photo check). The screenshots come from the app's web export (`EXPO_PUBLIC_DEBUG_MENU=1 npx expo export --platform web`) in the page's language, with the debug menu's Mock meals, Font size 1.3× (like a typical phone setting) and test profile Tomáš and Premium turned on (so Add meal shows no free-photo count), and the food photo picked from the gallery (`svickova` for Czech; for English, `bolognese`, with the first mock meal set to spaghetti bolognese for the shot) (with the photo screen's size-in-pixels line, which only builds with the debug menu show, hidden for the shot); a phone status bar is then drawn on top, so each is 412 × 947 px. The privacy pages, the Operator pages and the 404 page use `_layouts/default.html`; both layouts share `_includes/head.html` and `_includes/footer.html`.

The font is Literata, the app's font, served from `assets/fonts/` (SIL Open Font License, `assets/fonts/OFL.txt`), so the site loads nothing from other servers. The site follows the phone's or computer's light or dark mode. On every page the top bar with the logo and the links stays at the top of the window while the page scrolls; links to a section on the page stop below it. On the home page, phones and tablets (up to 1,100 px wide) get a row of section buttons under the logo (How it works, More ways to log, Free and Premium, Questions, For coaches and nutritionists) that scrolls sideways; a small inline script in `_layouts/home.html` marks the section in view. Without the script the buttons still work as plain links.

Below the food section the home pages list the other ways to log (`more`), then, after the calm band, Free and Premium (`free`, `premium`; what each includes follows the store listing in the app repository, `docs/store/google-play.md`, and the terms of use; no prices, Google Play shows them) and the questions (`faq`). When the free counts or Premium change in the app, these lines change too.

Shared links show a preview card (`og:` tags in `_includes/head.html`) with `assets/og-en.jpg` or `assets/og-cs.jpg` (1200 × 630 px: logo, headline and the page's hero photo). `jekyll-sitemap`, a plugin GitHub Pages supports, writes `/sitemap.xml`, and `robots.txt` points to it.

For search engines, `_includes/head.html` also lists the language versions of each page (`hreflang`; the list comes from the English page's front matter, `alternate`, `alternate_sk` and `alternate_pl`, and is the same on every version, with English as the default) and describes the website and the app on the home pages (structured data, schema.org). When the app is on Google Play, the description gets the store link and the free offer.

There is no Google Play link yet: the store buttons lead to the "coming soon" card, whose button opens an e-mail to support@ramoo.cz. When the app is on Google Play, they get the store link and the official badge.

## Where the policy text comes from

The privacy policy and the terms of use are written in the (private) app repository, `docs/legal/privacy-policy.{en,cs,sk}.md` and `docs/legal/terms-of-use.{en,cs,sk}.md`, next to the features they describe. This repository holds the published copies, with the real controller and contact and a short section on this website. When either changes in the app repository, the same change comes here, with a new date at the top of every language's page.

## Preview locally

```sh
gem install jekyll kramdown-parser-gfm
jekyll serve
```

Then open http://localhost:4000.

## Checks on pull requests

`.github/workflows/check-site.yml` runs on every pull request: it builds the site the way GitHub Pages does, checks that every link and picture inside the site exists (`scripts/preview/check_links.py`), and posts one comment with before | after screenshots of the pages that changed (home pages in both languages, desktop and phone, light and dark, and the Czech privacy policy; `scripts/preview/`), with the changed places framed, red in before and green in after (`compare.py` matches the rows of the two screenshots like lines in a text diff, so a section added in the middle frames only that section). The images are kept on a branch `site-preview-pr-<number>`, deleted when the pull request closes. The repository is public, so these Actions minutes are free.

## Domain

`CNAME` sets the custom domain `miska.ramoo.cz`. At the domain registrar, `miska.ramoo.cz` has a CNAME record pointing to `ramoo.github.io`.
