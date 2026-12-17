# GB Cart Dumper copy deck

Every public word for GB Cart Dumper, ready to paste. Page layout: `PAGE-SPEC.md` and `site/index.html`.
Images: `assets/` (regenerate with `python3 scripts/make_marketing.py`).

Written for the first public Android build. Until it has a public download, the page shows the Coming
soon lines and no buttons.

**Placeholders** (search for the braces):

| Placeholder | What goes there |
|---|---|
| `{{DOWNLOAD_URL}}` | The public download page |
| `{{TIP_3}}` `{{TIP_5}}` `{{TIP_10}}` `{{TIP_OTHER}}` | Stripe Payment Links for the four tip amounts |
| `{{SIZE}}` | The size of the public file |
| `{{GBCARTDUMPER_ICON_URL}}` | The uploaded site icon, for the structured data |

"Updated" is the date of the 1.0.5 release, October 25, 2026. Change it if the public file is built later.

**Naming rule:** the flasher's name (jrodrigo GB Cart Flasher rev.c) and its chip (FTDI) appear only
where a visitor needs them: the hero small print, the "Needs" row of the App facts card, the "Which
flasher works?" question, the search description and the trademark line. Everywhere else: "the flasher".
"Game Boy" and "Game Boy Color" appear only to say which cartridges it reads, always with the trademark
line. None of these names is in the app name, the icon or the wordmark. The drawn phone screens show
the app's own words, which include the chip's part number, and the cartridge in them is a made-up
"SAMPLE CART".

## Brand

- **Name:** GB Cart Dumper (slug and file names use `gbcartdumper`).
- **Tagline:** Back up cartridges from your phone.
- **One line:** Back up your Game Boy cartridges to your phone, no PC needed.
- **Voice:** plain, short, a little dry. Say what it does and what it won't do. No exclamation marks.
- **Colours:** ink `#0B0E13` (the app's own dark, text), slate `#161B22` (cards), teal `#2FD3B5` (data
  bits and highlights on dark), deep teal `#0A7A6D` (buttons and links on light, 4.8 to 1 on paper),
  amber `#F2B544` (the contacts, a dot), paper `#F4F6F8`, night `#0F1712` (the site's dark privacy band).
- **Motif:** a row of data bits: small squares, filled or outlined, in teal.
- **Type:** Inter on the site, weight 800 for headlines and 400 for body; Helvetica Neue in images.
- **Logo:** `assets/logo-*.png` (a plain cartridge with a dark label of data bits, a light grey-blue body
  and amber contacts, on dark slate), no words in it. `logo-1024-square.png` is full-bleed with square
  corners, for the site to round. Keep clear space of half the icon's width around it. Don't recolour it.

## Facts strip

Version 1.0.5 · Android 10 or later · Needs a flasher and USB host (OTG, on-the-go) · {{SIZE}} · Updated
October 25, 2026 · Free

## Home index row

- **Name:** GB Cart Dumper
- **One line:** Back up your Game Boy cartridges to your phone, no PC needed.
- **Platforms:** Android works; iPhone, PC, Mac and Linux don't apply (no build exists) ·
  **Price:** Free

## Website

### Hero

**Kicker:** GB Cart Dumper for Android

**Headline:** Back up cartridges from your phone.

**Body:** GB Cart Dumper backs up cartridges you own. Plug a flasher into your phone's USB-C port, put
a Game Boy or Game Boy Color cartridge in it, and the app saves the cartridge's ROM as a file in a
folder you choose. No PC and no account. It only reads: it never touches save data, never flashes and
never erases.

**Download line (now):** Download: coming soon.

**Download line (live):** Download for Android (free) · {{DOWNLOAD_URL}}

**Facts line:** Free. Android 10 or later.

**Small print:** Works with the jrodrigo GB Cart Flasher rev.c. Not affiliated with Nintendo. Game Boy
and Game Boy Color are trademarks of Nintendo.

### How it works

**Heading:** Plug in, scan, dump

1. **Plug in and choose a folder.** Connect the flasher, with the cartridge in it, to your phone's USB-C
   port, or through an OTG adapter, and allow USB access when Android asks. Tap Choose and pick where
   the files should go.
2. **Detect, then scan.** The first time, tap Auto-detect baud + MBC (memory bank controller). It tries
   the flasher's speeds and the common controllers until the cartridge's header reads back intact, and
   remembers the answer for that flasher. Then tap Scan cart to see the title, controller and size.
3. **Dump the ROM.** Tap Dump ROM. A progress bar counts through the cartridge, then the file lands in
   your folder, named after the cartridge's title and the date and time, ending in .gb or .gbc.

### Compare (anchor `compare`)

**Heading:** From a cartridge to a file

**In the cartridge:** The ROM is read one 16 KiB (kibibyte) bank at a time, in small packets. The app
checks each packet and asks for it again if one arrives damaged.

**On your phone:** One file, named after the title and the time. The app adds up the ROM and compares
the total with the checksum in the cartridge's header. If they differ it says so in the log, and it
still saves the file.

**Demo labels (drawn as page text, not in an image):** Cartridge · The flasher · Your phone · One bank at
a time · Checked, then saved.

### Details (anchor `on-purpose`, bento tiles)

**Heading:** What it does, and what it won't

- **ROM only.** It reads the cartridge's ROM and nothing else. It doesn't read or write save data, it
  doesn't flash and it doesn't erase.
- **Finds the right settings.** Auto-detect tries the flasher's speeds and the common memory
  controllers until the header reads back intact, and remembers the answer for that flasher. You can
  also pick the speed and controller yourself.
- **A header you can read first.** Scan cart shows the title, the controller, the ROM size, any save
  RAM size and whether the header checks out, before you dump anything.
- **It checks the dump.** After a dump the app adds up the ROM and compares it with the checksum in the
  header. A mismatch shows up as a warning in the log, and the file is saved either way.
- **Warns about duplicates.** If the folder already holds a dump with the same title, it tells you
  whether the contents are identical, then lets you save a new copy, overwrite the old one or cancel.
- **Plain file names.** The cartridge's title, then the date and time, ending in .gb or .gbc. A new dump
  gets its own name, so an old one isn't replaced unless you say so.
- **A log you can copy.** The last 200 lines of what the app did, with buttons to copy or clear them.
  Handy when something goes wrong.

Tile stats (small label over a big figure): tile 1 "Needs a PC" / No, tile 2 "Permissions" / None. Wide
tiles: 1, 2, 6 and 7 (rows of 2, 3, 2 on desktop).

### Privacy band (anchor `privacy`)

**Heading:** What it can see

GB Cart Dumper talks to the flasher over USB and nothing else. It asks for no permissions and has no
internet access, so nothing it reads can leave your phone. Android asks you to allow USB access for the
flasher, and you choose the folder yourself: dumps are saved there and nowhere else. It remembers the
speed and controller for each flasher you've used, in its own private storage. No account, no ads, no
analytics.

**Link:** Read the full privacy note → `/gbcartdumper-privacy`

**App facts card** (subtitle "GB Cart Dumper for Android"): Runs on: Android 10 or later, with USB host
(OTG, on-the-go) · Needs: A jrodrigo GB Cart Flasher rev.c, with its original firmware (it has an FTDI
FT232R USB chip) · Price: Free, tips welcome · Licence: Free to use. All rights reserved. ·
Permissions: None. Android asks you to allow USB access for the flasher · Network use: None · Data
collected: None. Foot: It has no internet permission. Tips happen on this website, never in the app.

**Tested with** (a line under the card, or its own row where there is room): the jrodrigo GB Cart
Flasher rev.c, the flasher it was written for. No phone list is given; any Android 10 or later phone
with USB host support should work.

### Tip jar (anchor `tip-jar`)

**Heading:** Free, with a tip jar

GB Cart Dumper is free, with no ads and no tracking. If it saved you a trip to a PC, a small tip helps
me keep it going.

**Buttons:** $3 · $5 · $10 · Other amount

**Coming soon line:** **Tips: coming soon.** The tip jar opens with the public download, with $3, $5
and $10 tips or any amount you like. (Tip card tag: "Opens with the public download".)

**Small print:** Cards, Apple Pay and Google Pay, handled by Stripe. No account needed. Tips unlock
nothing.

**After a tip (Stripe confirmation message):** Thank you. That really helps.

### Questions (anchor `questions`, two columns, numbered Q01 on)

**Which flasher works?**
The jrodrigo GB Cart Flasher rev.c, running its original firmware. It's built around an ATmega8515
chip and an FTDI FT232R USB chip, and GB Cart Dumper was written for it and tested with it. The app
only picks up that USB chip (ID 0403:6001) and speaks the rev.c's own protocol, so other flashers and
readers won't work, even if they use the same chip. The flasher's jumper sets its speed; auto-detect
finds the setting for you.

**Which phones work?**
Android phones and tablets running Android 10 or later that support USB host (OTG), with a way to plug
the flasher in: a USB-C port, or an OTG adapter. There's no iPhone, PC, Mac or Linux version.

**Which cartridges work?**
Plain ROM cartridges and the common memory controllers: MBC1, MBC2, MBC3 and MBC5, including the rumble
kind (MBC means memory bank controller). On MBC3 cartridges the ROM dumps fine, but the clock's state
isn't captured.

**Which ones won't dump right?**
MMM01 multicarts, MBC6, MBC7 (the kind with a motion sensor), the camera cartridge, TAMA5, HuC1 and
HuC3. The app spots them from the header and warns you, but it doesn't stop you from trying. MBC1
multicarts, with several games on one cartridge, can come out with the games mixed together, because
the flasher's firmware doesn't switch banks correctly on them. The app warns you when it sees one.

**Can it back up save data?**
No. It reads the ROM only. It never reads or writes the cartridge's save memory, so what's saved on
your cartridge is left alone.

**What does the checksum warning mean?**
After a dump the app adds up the ROM and compares the total with the checksum in the cartridge's
header. If they differ, the log shows a warning and the file is saved anyway. Usually it's a dirty
contact or a loose connection: clean the contacts, reseat the cartridge and dump again. A few
cartridges have a header that was never right, so the warning isn't always a bad dump. If a second dump
comes out byte for byte identical to the first, the app tells you, and the two readings agree.

**Why do I pick the folder every time?**
GB Cart Dumper doesn't remember the folder. You choose it again each time you open the app.

**What is auto-detect doing?**
It tries the flasher's speeds and the common memory controllers, one after another, until the
cartridge's header comes back intact. Then it remembers the speed and controller for that flasher, so
the next time it's already set. You can also pick both yourself from the Settings card.

**Do I need an account or internet?**
No. There's nothing to sign up for or sign in to, and the app has no internet permission, so nothing
you dump leaves your phone.

**Is it really free?**
Yes. It's free to use, with all rights reserved. Tips are optional and unlock nothing.

### Support links (anchor `support`)

- "GB Cart Dumper support has the fixes for the usual problems." → `/gbcartdumper-support`
- Privacy → `/gbcartdumper-privacy`
- Write to me → support+gbcartdumper@justusefulapps.com
- Small print: GB Cart Dumper is an independent app, not affiliated with or endorsed by the flasher's
  author. Not affiliated with Nintendo. Game Boy and Game Boy Color are trademarks of
  Nintendo. FTDI is a trademark of Future Technology Devices International Ltd. Android is a trademark
  of Google LLC. (c) 2026 Just Useful Apps LLC. Free to use. All rights reserved.

## SEO (search engine optimization)

- **Page title (41 or fewer):** GB Cart Dumper: back up cartridges
- **Description (160 or fewer):** GB Cart Dumper is a free Android app that backs up Game Boy and Game
  Boy Color cartridge ROMs through a jrodrigo GB Cart Flasher rev.c. No PC, no account.
- **Slug:** `/gbcartdumper` · subpages `/gbcartdumper-support`, `/gbcartdumper-privacy`
- **Support page:** title "GB Cart Dumper support"; description "Fixes for common GB Cart Dumper problems: no
  flasher found, USB access, auto-detect failing, a greyed-out Dump ROM button and checksum warnings."
- **Privacy page:** title "GB Cart Dumper privacy"; description "GB Cart Dumper collects nothing and has
  no internet permission. What it reads, what it keeps, and how tips are handled."
- Both subpages keep the site's default social image.
- **Social image:** `assets/social-card.png` (1200x630)

## Alt text

| File | Alt text |
|---|---|
| `logo-*.png` | GB Cart Dumper app icon: a plain cartridge with a dark label of data bits and amber contacts |
| `wordmark-on-light.png`, `wordmark-on-dark.png` | GB Cart Dumper |
| `social-card.png` | GB Cart Dumper: back up cartridges from your phone, with a phone showing the app |
| `phone-1-flasher-attached.png`, `web-gbcartdumper-1-flasher-attached.jpg` | GB Cart Dumper with a flasher attached: the Auto-detect button, the Settings card with baud rate, memory controller and save folder, the Scan cart and Dump ROM buttons and an empty log |
| `phone-2-auto-detect.png`, `web-gbcartdumper-2-auto-detect.jpg` | After auto-detect: a teal tick and "Detected, 375000 baud, ROM only", the folder chosen and a log of the sweep |
| `phone-3-scan-result.png`, `web-gbcartdumper-3-scan-result.jpg` | A scanned cartridge called SAMPLE CART: its .gb file type, ROM only controller, 32 KiB size and header OK, with Dump ROM ready |
| `phone-4-dumping.png`, `web-gbcartdumper-4-dumping.jpg` | The Dumping ROM progress bar at 16 of 32 KiB, with a cancel button beside the greyed-out Scan cart and Dump ROM buttons |
| `phone-5-saved.png`, `web-gbcartdumper-5-saved.jpg` | The Last dump saved card with the new file's name, and a log ending in Global checksum OK and the saved file |

## Privacy page (`/gbcartdumper-privacy`, titled "GB Cart Dumper privacy")

**Privacy**

GB Cart Dumper doesn't collect, store or send any information about you. It has no account, no ads and
no analytics, and it has no internet permission, so it can't send anything anywhere.

Here's what it uses, all of it on your phone. It talks to the flasher over USB. Android asks you to
allow USB access for the flasher, and the app shows the flasher's name and serial number on screen. It
also uses that serial number to remember the flasher's settings.

You choose a folder with Android's own folder picker, and dumps are saved there. Before it saves, the
app looks at the names of the files in that folder, and reads earlier dumps that share the new dump's
title, so it can tell you about a duplicate. It doesn't read or keep anything else in the folder. It
doesn't remember which folder you chose, so you pick it again each time you open the app. Android
itself may keep the access you granted until you clear the app's storage or uninstall it.

It keeps a few things in the app's own private storage: for each flasher you've used, the speed (baud
rate) and memory controller that worked, and when they were found. Clear the app's storage or uninstall
it to remove them. The log on screen stays in the phone's memory only and is gone when the app closes;
Copy log puts it on your clipboard, and only when you tap it.

GB Cart Dumper turns Android's backup off, so those few settings aren't copied to your Google
account's backup.

Nothing is kept on any server, so there's nothing to delete there. GB Cart Dumper is meant for adults
and isn't aimed at children.

Tips are optional. If you tip through this website, the payment is handled by Stripe on its own page,
and Stripe's privacy policy applies. GB Cart Dumper never sees your card details.

This website is hosted by Squarespace. It uses the cookies it needs to work, and, only if you accept
them in the cookie banner, cookies that count visits. The site privacy page (link to `/privacy`) has
more.

Questions: support+gbcartdumper@justusefulapps.com

Last updated: December 2026.

Back to GB Cart Dumper (link to `/gbcartdumper`)

**At a glance card:** Collects: Nothing about you · Internet: No permission, so no connections at all
· Permissions: None; Android asks you to allow USB access for the flasher · Files: Dumps in the folder
you choose; it also checks that folder for earlier dumps of the same title · Saved on the phone: Each
flasher's speed and controller · Backup: Off · Tips: Handled by Stripe on its own page; card details
never seen · Cookies: This website only. See the site's Privacy page.

## Support page (`/gbcartdumper-support`, titled "GB Cart Dumper support")

**Support** (first paragraph, then each fix under its own H3)

If GB Cart Dumper can't see your flasher, plug it straight into your phone's USB-C port, or through an
OTG adapter, and tap Rescan. Put the cartridge in the flasher before you scan. If you use a hub, try
the flasher on its own first.

**H3: No flasher**

The device card says No flasher until Android lists the flasher on USB. Check the cable and any
adapter, unplug the flasher and plug it back in, then tap Rescan. Your phone needs USB host (OTG)
support, and the flasher has to be a jrodrigo GB Cart Flasher rev.c.

**H3: Android never asks for USB access**

Android asks the first time you tap Auto-detect or Scan cart. If you chose Don't allow, unplug the
flasher, plug it back in and try again.

**H3: Auto-detect failed**

Reseat the cartridge, unplug the flasher and plug it back in, then run auto-detect again. If it still
fails, pick the speed from the Baud rate list and the controller from the MBC list yourself, then tap
Scan cart. The flasher's jumper sets its speed, so the speed you pick has to match it.

**H3: The scan looks wrong**

A garbled title, a card that says header BAD, or a log line that says LOGO MISSING means the cartridge
isn't being read cleanly. Reseat it, clean its contacts and scan again. If it keeps happening, try
another baud rate.

**H3: Dump ROM is greyed out**

It needs three things: a flasher attached, a cartridge you've scanned, and a save folder. It also stays
grey while something else is running. The app forgets the folder each time you open it, so tap Choose
again.

**H3: A checksum or multicart warning**

A checksum warning means the total of the ROM didn't match the header's checksum. The file is still
saved. Clean the contacts, reseat the cartridge and dump again; if the second file is identical, the
app tells you. A multicart warning means a cartridge with several games on it, which this flasher's
firmware can mix together.

**H3: It says a cartridge is unsupported**

Some controllers, such as MMM01, MBC6, MBC7, TAMA5, HuC1 and HuC3, and the camera cartridge, can't be
dumped correctly with this flasher. The app warns you, and you can still try, but expect a file that may be wrong.

**H3: Identical or similar ROM already saved**

The app found a dump with the same title in your folder. "Identical" means the contents match byte for
byte; saving again just leaves a second copy. "Similar" means the contents differ. Save as new keeps
both files; Overwrite deletes the older one; Cancel stops.

**H3: Still stuck?**

Write to support+gbcartdumper@justusefulapps.com with your phone model, your Android version, the
flasher's speed setting and the log, copied with the copy button on the Log card.

Back to GB Cart Dumper (link to `/gbcartdumper`)

**Fix demo beside the text** (support page, drawn): the device card says Flasher attached with a red
"Auto-detect failed" line; the cartridge is reseated and the flasher replugged; Re-run auto-detect is
tapped and the line turns teal with the speed and controller it found. Caption steps: 1 Reseat the
cartridge · 2 Unplug and replug the flasher · 3 Run auto-detect again.

## Store listing

None. GB Cart Dumper is offered by direct download only. If a store listing is ever made, use:

- Privacy policy URL: `https://justusefulapps.com/gbcartdumper-privacy`
- Website: `https://justusefulapps.com/gbcartdumper`
- Contact email: `support+gbcartdumper@justusefulapps.com`

### In-app purchases

None. Tips happen on the website only.

## Changelog

- 1.0.5: a themed icon for Android 13 and later.
- 1.0: the first release: auto-detect, scan, dump, a duplicate check and a log you can copy.

## Launch blurbs

**Short:** GB Cart Dumper is a free Android app that backs up Game Boy and Game Boy Color cartridges
through a jrodrigo GB Cart Flasher rev.c on your phone's USB-C port. No PC, no account, no internet.
justusefulapps.com/gbcartdumper

**Long:** GB Cart Dumper reads the ROM from a Game Boy or Game Boy Color cartridge and saves it as a
.gb or .gbc file in a folder you choose, using a jrodrigo GB Cart Flasher rev.c plugged into the
phone's USB-C port. It finds the flasher's speed and the cartridge's memory controller, shows the header
before it dumps, and checks the result against the header's checksum. It only reads: no save data, no
flashing, no erasing. It has no internet permission and collects nothing. Free, with a tip jar.
justusefulapps.com/gbcartdumper
