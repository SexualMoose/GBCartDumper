# GB Cart Dumper page spec (Just Useful Apps, Squarespace 7.1)

The page is built from this file, literally. Words come from `COPY.md`; images from `assets/`
(regenerate with `python3 scripts/make_marketing.py`); `site/index.html` is a static mock of the page.
Build it by duplicating the newest phone-app page and its two subpages (already in the Coming soon
shape), then replacing section by section.

## Decisions (December 2026)

| Question | Answer |
|---|---|
| Platforms | Android works (green dot). iPhone, PC, Mac and Linux don't apply: no build exists. Minimum Android is 10. It needs USB host (OTG) and the flasher. |
| Business model | Free with optional tips: $3, $5, $10, other amount, as Stripe Payment Links. Tips live on the website only; the app has no tip links and no in-app purchases. |
| Download | Coming soon, no buttons, until the conditions below are met. |
| Licence | Free to use. All rights reserved. The page says this and never names another licence. |
| Naming | The flasher's name and chip appear only where needed (see the COPY.md naming rule). Game Boy and Game Boy Color appear only as plain descriptions, with the trademark line. |
| Icon | The kit mark is drawn in `scripts/make_marketing.py`: a plain cartridge with a few data bits. It has no console shape and no company wording or colours. |
| Screenshots | Drawn from the app's own layout, card order and wording at 1080 by 2400 pixels. The cartridge in them is a made-up "SAMPLE CART". |

## Launch state and the conditions that end it

**Now:** no download or tip buttons. The hero shows "Download: coming soon." The tip section shows
"Tips: coming soon." and the tip card's tag reads "Opens with the public download".

**The download goes live when all of these are true:**

1. A public download host has been chosen and the public file is on it. `{{DOWNLOAD_URL}}` is filled in;
   the hero line switches to the "Download line (live)" in COPY.md.
2. The uploaded build has been checked against the Privacy text: its merged manifest asks for no
   permissions and no network access, and it stores nothing beyond what the Privacy page lists. Only
   then do "Network use: None", "Data collected: None" and "collects nothing" stay on the page.
3. `{{SIZE}}` in the facts strip is filled from the uploaded file, and "Updated" matches its date.
4. The download carries the notices for the libraries it bundles, and the licence file in it says
   "Free to use. All rights reserved."

**Tips go live when** payment links exist for the four amounts. Fill `{{TIP_3}}` `{{TIP_5}}`
`{{TIP_10}}` `{{TIP_OTHER}}`.

## Page `/gbcartdumper` (title "GB Cart Dumper", hidden from navigation)

Section order, grid and anchors as on the other phone-app pages. Every section after the hero gets the
anchor in brackets (it becomes the margin label and a rail stop).

| # | Section (anchor) | Blocks |
|---|---|---|
| 0 | Hero (none) | Hero block `gbcartdumper-hero-rail.html` (icon `gbcartdumper-icon-256.png` on the Squarespace CDN, rail). Text cols 2-12: kicker, H1, body, "Download: coming soon.", facts line, small print. Right cols 15-26: phone frame showing `web-gbcartdumper-3-scan-result.jpg` |
| 1 | How it works (`how-it-works`) | Phone frame left, stepping through `web-gbcartdumper-1-flasher-attached.jpg`, `-2-auto-detect.jpg` and `-4-dumping.jpg` as steps 1, 2 and 3 are chosen; H2 and the three numbered steps right |
| 2 | From a cartridge to a file (`compare`) | H2 and two short text columns (In the cartridge, On your phone) above a page-text demo of five labels (cols 2-26): Cartridge, The flasher, Your phone, One bank at a time, Checked then saved |
| 3 | What it does (`on-purpose`) | H2 "What it does, and what it won't" plus bento block `gbcartdumper-bento.html` (seven tiles; stat tiles 1 and 2; wide tiles 1, 2, 6, 7) |
| 4 | What it can see (`privacy`) | Darkest band: H2, paragraph cols 2-18, link "Read the full privacy note" to `/gbcartdumper-privacy`, facts block `gbcartdumper-facts.html` (App facts card from COPY.md) |
| 5 | Tip jar (`tip-jar`) | H2, paragraph and "Tips: coming soon." left; tip card block `gbcartdumper-tip.html` right |
| 6 | Questions (`questions`) | H2 plus the ten H3 and paragraph pairs in two columns (they number themselves Q01 on) |
| 7 | Support (`support`) | Links to `/gbcartdumper-support` and `/gbcartdumper-privacy`, the support address, the trademark line from COPY.md |

**Images:** the page uses the drawn phone screens in a phone frame (300 by about 667 px), web copies
`assets/web-gbcartdumper-*.jpg` (720 by 1600, under 150 KB each). The only upload besides them is the
full-bleed site icon `gbcartdumper-icon-256.png` (site repo `site/icons/`, made from
`assets/logo-1024-square.png`, alt "") for the hero block and the home row; the site rounds it. Alt text
for every image is in `COPY.md`. No sentence is baked into any image except the social card's
tagline.

**Page settings:** SEO (search engine optimization) title and description from COPY.md, social image
`assets/social-card.png`, hidden from navigation.

**Structured data:** `site/gbcartdumper-schema.html` goes in Page Header Code Injection once the site is
on the Core plan and the app has a public download. Not before. Fill `{{GBCARTDUMPER_ICON_URL}}` and
`{{DOWNLOAD_URL}}` first.

## Subpages

| Slug | Title | Content |
|---|---|---|
| `/gbcartdumper-support` | GB Cart Dumper support | Support text from COPY.md, address `support+gbcartdumper@justusefulapps.com` as text, the fix demo (described in COPY.md) beside the text |
| `/gbcartdumper-privacy` | GB Cart Dumper privacy | Privacy text cols 2-16, the "At a glance" card from COPY.md cols 18-26 |

Both duplicated from the newest phone-app subpages, not in navigation; each ends with "Back to GB Cart
Dumper" linking to `/gbcartdumper`. SEO titles and descriptions are in COPY.md.

## Home index row

Copy a `<li class="jua-app">` row in the site's home apps index: the next number after the newest row,
listed first (newest first), `data-p="android"`, Android dot `on`, iPhone, PC, Mac and Linux dots empty,
hidden line "Works on Android.", name GB Cart Dumper, one line from COPY.md, price "Free", link
`/gbcartdumper`, icon the uploaded `gbcartdumper-icon-256.png` with `view-transition-name: gb-icon`. The
same one line goes in the `/support` row: `<p><a href="/gbcartdumper-support">GB Cart Dumper
support</a><br>Android app. <one line></p>`.

## Store metadata

None for now: direct download only. If a listing is ever made: website
`https://justusefulapps.com/gbcartdumper`, privacy policy
`https://justusefulapps.com/gbcartdumper-privacy`, contact `support+gbcartdumper@justusefulapps.com`.
