# miska.ramoo.cz

The public website of the Miska app: a presentation home page, the contact, the privacy policy and the terms of use in the app's languages: English, Czech, Slovak, Polish and German. GitHub Pages builds it with Jekyll from this repository (branch `main`, root folder); there is no build step of our own.

| Page | Address | Source |
|------|---------|--------|
| Home (English) | https://miska.ramoo.cz/ | `index.md` |
| Home (Czech) | https://miska.ramoo.cz/cs/ | `cs/index.md` |
| Home (Slovak) | https://miska.ramoo.cz/sk/ | `sk/index.md` |
| Home (Polish) | https://miska.ramoo.cz/pl/ | `pl/index.md` |
| Home (German) | https://miska.ramoo.cz/de/ | `de/index.md` |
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
| Privacy policy (German) | https://miska.ramoo.cz/de/datenschutz/ | `de/datenschutz.md` |
| Terms of use (German) | https://miska.ramoo.cz/de/nutzungsbedingungen/ | `de/nutzungsbedingungen.md` |
| Impressum (German) | https://miska.ramoo.cz/de/impressum/ | `de/impressum.md` |
| Product packs (English) | https://miska.ramoo.cz/product-packs/ | `product-packs.md` |
| Product packs (Czech) | https://miska.ramoo.cz/cs/balicky-vyrobku/ | `cs/balicky-vyrobku.md` |
| Product packs (Slovak) | https://miska.ramoo.cz/sk/balicky-vyrobkov/ | `sk/balicky-vyrobkov.md` |
| Product packs (Polish) | https://miska.ramoo.cz/pl/pakiety-produktow/ | `pl/pakiety-produktow.md` |
| Product packs (German) | https://miska.ramoo.cz/de/produktpakete/ | `de/produktpakete.md` |

The app links to the two privacy policy addresses and the two terms of use addresses (Premium screen; the English one is also in Google Play), so they must not change.

## Languages

The website has every language the app has, also one that is still being prepared for the store version. `_data/languages.yml` lists them; the top bar's language menu (`_includes/languages.html`, a plain `<details>` without a script) shows them all, with only the code of the current one on a phone. The English page of a set names its other versions in the front matter (`alternate` for Czech, `alternate_sk`, `alternate_pl`, `alternate_de`); a page without a version in some language leads to that language's home page.

To add a language: a line in `_data/languages.yml`, a block in `_data/home.yml`, `<code>/index.md` and the legal pages, `alternate_<code>` in the front matter of the English pages, the footer links in `_includes/footer.html`, `assets/og-<code>.jpg`, the app screenshots in `assets/home/<code>/` and the page in `scripts/preview/shoot.mjs`.

The Slovak, Polish and German questions (`faq`) say that the app does not have the language in the store yet, and the Polish ones that it is not available in Poland. When a language goes out with the app, change that answer.

The operator's details (name, address, IČO, as § 435 of the Czech Civil Code requires) are on the Operator pages, linked from the footer of every page; the footer itself shows only links and the contact e-mail. The privacy policies name the controller separately. The German one is called Impressum, as German law (§ 5 DDG) expects; keep it in the footer of every German page.

The Product packs pages say what the app's product packs are, credit Open Food Facts and offer the packs for download under the ODbL, as that licence asks for a database made from another one. They link to the public files on the app's production backend, so they change if that address changes (`packsBaseUrl` in `src/foods/productPacks.ts` of the app repository). The app's About screen is to link to them, so their addresses must not change either.

## Home page

All home pages use `_layouts/home.html` with `assets/home.css`. All their texts are in `_data/home.yml`, one block per language, so a text change or a new language never touches the layout. Pictures are in `assets/home/`. The food photos are generated with Recraft, and each page shows what people eat there (`hero_photo` and `dish_photos` in `_data/home.yml`): Czech, Slovak and Polish dishes on their pages (the German page reuses photos that fit, until it has its own), dishes known around the world on the English page, which is the page for every other country. A new photo is checked against how the dish is really served before it goes in (Czech bread dumplings are flat slices, svíčková is grey-brown beef, never pink). The hero shows its dish without the table: `<hero_photo>-plate.webp`, the plate cut out of the hero photo on a transparent ground, so a new `hero_photo` needs one too. App screenshots are per language in `assets/home/<code>/` (`home`, `add` and `review`, the photo check, each also as `-dark`), 824 × 1894 px with a phone status bar drawn on top, taken from the app's web export with the app repository's `npm run release:pictures`; the photo check shows the page's `hero_photo`. The site shows them in its own look, light or dark, and swaps them with the button in the top bar (`_includes/app-screen.html`; only the shown set is downloaded). The green panel shows Home in both looks on two phones, the one in the site's look in front. The privacy pages, the Operator pages and the 404 page use `_layouts/default.html`; both layouts share `_includes/head.html` and `_includes/footer.html`.

The font is Literata, the app's font, served from `assets/fonts/` (SIL Open Font License, `assets/fonts/OFL.txt`), so the site loads no fonts from other servers. The site follows the phone's or computer's light or dark mode until the visitor picks the other look with the button in the top bar (`_includes/look.html`, which also holds all the dark colors; the choice stays in the visitor's browser, no cookie). On every page the top bar with the logo and the links stays at the top of the window while the page scrolls; links to a section on the page stop below it. On the home page, phones and tablets (up to 1,100 px wide) get a row of section buttons under the logo (How it works, More ways to log, Free and Premium, Questions, For coaches and nutritionists) that scrolls sideways; a small inline script in `_layouts/home.html` marks the section in view. Without the script the buttons still work as plain links. A click on a section link scrolls there smoothly.

The home pages move a little: the hero phone takes the photo and its result slides up (once, when the phone comes into view), the wave under the headline draws itself, and the phones and dishes shift with the scroll. It is all CSS, apart from a few inline lines that start the phone. Everything is readable without it, and it is off for people who ask their device for less motion.

Below the food section the home pages list the other ways to log (`more`), then, after the calm band, Free and Premium (`free`, `premium`; what each includes follows the store listing in the app repository, `docs/store/google-play.md`, and the terms of use; no prices, Google Play shows them) and the questions (`faq`). When the free counts or Premium change in the app, these lines change too.

Shared links show a preview card (`og:` tags in `_includes/head.html`) with `assets/og-<code>.jpg` (1200 × 630 px: logo, headline and the page's hero photo). `jekyll-sitemap`, a plugin GitHub Pages supports, writes `/sitemap.xml`, and `robots.txt` points to it.

For search engines, `_includes/head.html` also lists the language versions of each page (`hreflang`; the same list on every version, with English as the default) and describes the website and the app on the home pages (structured data, schema.org). When the app is on Google Play, the description gets the store link and the free offer.

The app is on Google Play since the end of December 2026, and the store buttons lead there (`store_url` in `_data/home.yml`). The Polish page has no `store_url`, because the app is not released in Poland yet: its buttons lead to the "coming soon" card, whose button opens an e-mail to support@ramoo.cz. When Poland is released, the page gets `store_url` and texts like the other languages.

## Counting visits

**Cloudflare Web Analytics** counts the visits: pages, countries, kinds of devices and the sites people came from. It uses no cookies and keeps nothing in the visitor's browser. `_includes/analytics.html` adds its script to every page, the only script from another server, when `cloudflare_token` in `_config.yml` is filled in; the token is public. The numbers are in the [Cloudflare dashboard](https://dash.cloudflare.com/) under Web Analytics, six months back. It does not count clicks or read `utm_` tags. The preview screenshots block the script, so they are not counted.

The **store buttons** carry a `referrer` with `utm_source=miska-web` and `utm_campaign=home-<language>`, added to `store_url` in `_layouts/home.html`. The Play Console shows how many people came through them under User acquisition > Acquisition reports, as a tracked channel; Google hides very small numbers. The structured data keeps the plain address.

What is sent is described in the privacy policies, section "This website". When the counting changes, they change too.

## Where the policy text comes from

The privacy policy and the terms of use are written in the (private) app repository, `docs/legal/privacy-policy.{en,cs,sk,pl,de}.md` and `docs/legal/terms-of-use.{en,cs,sk,pl,de}.md`, next to the features they describe. This repository holds the published copies, with the real controller and contact and a short section on this website. When either changes in the app repository, the same change comes here, with a new date at the top of every language's page.

## Preview locally

```sh
gem install jekyll kramdown-parser-gfm
jekyll serve
```

Then open http://localhost:4000.

## Checks on pull requests

`.github/workflows/check-site.yml` runs on every pull request: it builds the site the way GitHub Pages does, checks that every link and picture inside the site exists (`scripts/preview/check_links.py`), and posts one comment with before | after screenshots of the pages that changed (home pages: English and Czech on desktop and phone, light and dark, Slovak and Polish in light; and the Czech privacy policy; `scripts/preview/`), with the changed places framed, red in before and green in after (`compare.py` matches the rows of the two screenshots like lines in a text diff, so a section added in the middle frames only that section). The images are kept on a branch `site-preview-pr-<number>`, deleted when the pull request closes. The repository is public, so these Actions minutes are free.

## Domain

`CNAME` sets the custom domain `miska.ramoo.cz`. At the domain registrar, `miska.ramoo.cz` has a CNAME record pointing to `ramoo.github.io`.
