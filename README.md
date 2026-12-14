# miska.ramoo.cz

The public website of the Miska app: a short introduction, the contact and the privacy policy in English and Czech. GitHub Pages builds it with Jekyll from this repository (branch `main`, root folder); there is no build step of our own.

| Page | Address | Source |
|------|---------|--------|
| Home (English) | https://miska.ramoo.cz/ | `index.md` |
| Home (Czech) | https://miska.ramoo.cz/cs/ | `cs/index.md` |
| Privacy policy (English) | https://miska.ramoo.cz/privacy/ | `privacy.md` |
| Privacy policy (Czech) | https://miska.ramoo.cz/cs/soukromi/ | `cs/soukromi.md` |

The app links to the two privacy policy addresses, so they must not change.

## Where the policy text comes from

The privacy policy is written in the (private) app repository, `docs/legal/privacy-policy.{en,cs}.md`, next to the features it describes. This repository holds the published copy, with the real controller and contact and a short section on this website. When the policy changes in the app repository, the same change comes here, with a new date at the top of both pages.

## Preview locally

```sh
gem install jekyll kramdown-parser-gfm
jekyll serve
```

Then open http://localhost:4000.

## Domain

`CNAME` sets the custom domain `miska.ramoo.cz`. At the domain registrar, `miska.ramoo.cz` has a CNAME record pointing to `ramoo.github.io`.
