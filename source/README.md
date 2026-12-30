# How Phaistos is built (since 27 December 2026)

PHAISTOS  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.

The owner's rule of 27 December 2026: "I want my apps to not have any dependencies on any other apps, not even the ones that I make.
Everything should always be optional and the apps be self sustained." So Phaistos is built from its own repositories alone. This
folder holds everything that makes it. Until that day its build tools lived in Ingenium's repository (`source/build/phaistos` in
Ingenium-Mac-Mini), and they moved here whole.

## The page is Phaistos's source

`phaistos.html` at the top of this repository, with the files beside it (`carried-*.txt`), is Phaistos as released (3.87). The
other Phaistos repositories (Phaistos-Windows, Phaistos-Fire-Tab and Phaistos-IOS) carry the same page, and their own tools make
each device's copy of it.

A change to Phaistos is a pass on this page: a short script in `passes/` that reads the page as it is and writes the next one,
the way Carpe Diem's and The Forge's changes are made. A pass reads nothing of Ingenium or of any other app.

- `passes/phaistos_388` (Phaistos 3.88, 27 December 2026): the first pass. It takes out a store of Ingenium's build kits that every
  Phaistos page carried and never used (`drop_ingenium_kits.py`, whose notes say why and how it was checked), sets the version and
  adds a What is new line in Phaistos's eight languages (`phaistos388.py`). `release388.py` writes it into the four repositories.
- `passes/phaistos_389` (Phaistos 3.89, 27 December 2026): The web in the side bar (the Browser and Clavis, just under Studio); the
  twelve instruments in antique gold with deeper fittings, calmer (24 pictures a second when untouched, still while the window is
  behind), and the scroll's paper painted again; Settings and the Guide in heads as tall as Mentes's, raised in gold; four lines of
  What is new in the eight languages (`phaistos389.py`, whose notes say each change). `release389.py` writes it into the four.

- `passes/phaistos_390` (Phaistos 3.90, 27 December 2026): Phaistos's own Author Studio, its first, at the owner's word on its preview
  ("Build Phaistos studio"): `phx-studio.js` and `phx-studio.css` (a key in the top bar; The page, Changes and Versions; its changes kept
  on the device as data, laid on each page, holding in every language; chats, notes, fields and the apps inside never changed), its 76
  lines in the seven word lists and two lines of What is new in the eight languages (`phaistos390.py`); `t_studio390.js` tests it
  (24 checks); `release390.py` writes it into the four.

- `passes/phaistos_391` (Phaistos 3.91, 27 December 2026): Settings's Sound card and the list of what each person's profile keeps
  name Phaistos, not Ingenium (the owner's rule: Phaistos names Ingenium only where Ingenium is a provider); Opes's astrolabe draws at
  most 24 pictures a second while only seen (20 on a screen that shows 60) and 30 under the pointer, as Ingenium 8.95's, still never
  resting while seen; two lines of What is new in the eight languages (`phaistos391.py`); `release391.py` writes it into the four.
- `passes/phaistos_392` (Phaistos 3.92, 28 December 2026): Settings and the Guide without the gold of 3.89, wearing the cards and keys of
  the other pages; every head as wide as the page beneath it and taller on a larger screen, Home's page too; each page whole at once
  (each head's still picture is its own city, laid where the live city will stand, and each instrument shows its own still picture
  until it is drawn); cooler (15 pictures a second when left alone, none while the window is not in front); the instruments as tall as
  their heads, worked by a press anywhere near them, and larger corner keys; the words over the cities stronger, or on a card of their
  own (Settings, Look and feel); Home's Write key in butter yellow; Settings says Phaistos calls you; six lines of What is new in the
  eight languages (`phaistos392.py`). `stills392.js` draws the stills from the page itself (kept in `make/renders/pool392`),
  `embed392.py` lays them in, and `release392.py` writes it into the four.
- `passes/phaistos_393` (Phaistos 3.93, 28 December 2026): more of Phaistos in your language. Ingenia's folders (the drawer, each
  folder's notes and timeline, and what Ingenia says as it makes folders and brings their notes up to date), Schedae's filters and the
  headings of its days, the names of its papers, the headings of the chat lists, the Engine card and its keys, Memoria's plates, some
  keys of the browser and the names of the rows in Display; and every line of What is new, from 3.92 back to the first version. Each of
  the seven word lists takes 394 lines whole, 3 with parts inside and 121 with changing parts, from `words393.json`, Phaistos's own copy
  of them, made by Phaistos's own rules for its word lists (those of `make/make_phaistos.py`), with one change: its own papers and its
  own What is new keep their translations though they name a purple thing. Three lines of What is new in the eight languages
  (`phaistos393.py`, whose notes say each step). `release393.py` writes it into the four.
- `passes/phaistos_394` (Phaistos 3.94, 28 December 2026): English (UK) and English (US) in the language list, at the owner's word
  ("British English and American English in every app's language chooser"). English (UK) stays first and is still the language of a
  device set to English until a person chooses another. English (US) has a word list of its own (`ing-lang-en-US`), made from the
  lines Phaistos's seven word lists know, each in American spelling, with `en_us394.json`, Phaistos's own copy of the spellings that
  differ, of the few words the United States says otherwise and of the American forms of a date; a date in figures surely written
  in the British order is written in the American order. The language key, its list, the doors' list and Settings's list show
  which English is set, the flag of the United States for English (US). One line of What is new in the eight languages
  (`words394.json`). `t_us394.js` tests it (33 checks, by Day and by Night); `release394.py` writes it into the four.
- `passes/phaistos_395` (Phaistos 3.95, 29 December 2026): the paid pages, as approved on their preview, with selling off. The
  owner's words: "I want you to also add the the different payable tiers inside of Phaistos for its premium features such as the
  Vesta, Ingenia, and Memoria pages as well as the Adamas pages"; of the preview, "I approve of the previews, please build them into
  the app". Each of Vesta, Memoria, Ingenia and Adamas on its own, Plus (Vesta and Memoria) or Pro (all four, for less), once to
  keep or each month. A page a version sells and a device holds no key for shows the plaque in place of its contents. A key is a
  small file signed with the owner key and checked on the device with the public keys the page already trusts for the owner's
  permissions; nothing is sent anywhere. Settings, in its Ownership room: Your pages, and, only where the owner key was brought in,
  Selling these pages (See Phaistos as a buyer, prices kept as a draft, ways to pay, Make a key). The stores need the owner's
  developer accounts and cannot be switched on yet. `pages395.json` is the sheet this version carries (selling false: every page
  stays open for everyone). `phx-pages.js` and `phx-pages.css` are the module and its four looks; `lines395.py` holds its words in
  the seven languages and the line of What is new; `en_us395.json` is this folder's own copy of the American spellings.
  `t_pages395.js` tests it on test copies that trust an owner key the test makes; `release395.py` writes it into the four.
- `passes/phaistos_396` (Phaistos 3.96, 29 December 2026): the browser, quicker and surer, at the owner's list ("Browsers in Ingenium
  and Phaistos: find why they are slow and sometimes fail to open sites, and fix it"). Measured first on GitHub's Mac and a Windows
  machine through the same tab host: every front page opened, one at a time, as fast as a plain web view; but twelve sites asked for at
  once took 38 seconds on the Mac, and "Reopen them" asked for every tab of last time at once. `browser_sleep396.py`: the tabs from last
  time come back asleep, each opened only when it is first shown. `browser_typed396.py`: a site typed by its name alone is tried as
  https:// first and, if that cannot be reached, as http:// once, marked not secure. Two lines of What is new in the eight languages
  (`lines396.py`, the Kreyol a best effort); `t_browser396.js` tests it (31 checks, by Day and by Night); `release396.py` writes it into
  the four.
- `passes/phaistos_397` (Phaistos 3.97, 29 December 2026): Opes, further, at the owner's approval of the recommendations for Opes ("I
  approve of all of your recommendations, please build them all into both Ingenium and Phaistos"). `opes_page397.py` (with
  `opes_page397.js`): the Add-ons on the shelf (A.N.T. Landscape, Sapling Tree Gen, Archimesh, Extra Mesh Objects, Sun Position and
  LoopTools from extensions.blender.org, each checked against the SHA-256 its list gives; BlenderGIS for a later build); the queue in
  At work (Pause, Hold, Carry on, Stop), the heat guard (processor cores, the graphics chip) and quiet hours (at night, on mains
  power); Made in Opes (each work by Day and by Night, its record, three ways to begin one); the room Blender takes and its newer
  versions on its card. `opes_chat397.html`: Opes's tool in Chat (a scene recipe, never code, asked first, the picture under the
  answer) and a Tools key in the top bar. `conn397.py`: each connection's pages, Only read, Ask before every change and its uses.
  `opes_app397.py` (with `opes_scene397.py`, the one script that builds a scene in Blender): the computer app's side, put into
  `phaistos_app.py` in Phaistos-Mac and Phaistos-Windows by `release397.py`. The words in the seven lists (`words397.py`) and three
  lines of What is new in the eight languages (`lines397.py`, the Kreyol a best effort). `t_opes397.py` tests the computer's side (45
  checks; with --real, a real Blender draws a recipe by Day and by Night and an add-on is got from Blender's platform), `t_opes397.js`
  the page (41 checks, by Day and by Night).
- `passes/phaistos_398` (Phaistos 3.98, 29 December 2026): the sky and the day, at the owner's words ("I want you to make clicking
  on the live time to open up the Sky page panel instead of the Vesta page on both Ingenium and Clavis and Phaistos", 29 November;
  "The sky buttons should also be coloured, they look too plain as just white", 29 December). `phx-skyday.css` and `phx-skyday.js`:
  Phaistos's own copy of the panel, opened by the time in the top bar; each sky key in Phaistos's own colours, in Sky and in Blush,
  by Day and by Night, raised under the pointer, never light purple; Phaistos's own lines (its welcome, the shapes of the day, the
  seasons); Clepsydra, which the time opened since 3.8, one key inside it. `page398.json` holds the three changes to the page (the
  time's old key gives way, and the day colour guard leaves the panel alone). `phaistos398.py` puts it into the page with its words
  in the seven lists (`words398.py`), American English (`en_us398.json`) and two lines of What is new in the eight languages
  (`lines398.py`); `release398.py` writes the version lines. `t_sky398.js` tests the page in the four looks and in every language.
- `passes/phaistos_399` (Phaistos 3.99, 29 December 2026): Opes's programs beside Blender, at the owner's approval of the
  recommendations for Opes ("I approve of all of your recommendations, please build them all into both Ingenium and Phaistos and
  really push both apps and expand and enhance them both further"). Krita 6.0.5, Inkscape 1.4.4, FFmpeg 9.1 and glTF Transform 4.5.1
  are got the way Blender is, each checked against the fingerprint read on 29 December 2026 from its makers' (or, for FFmpeg, whose
  makers publish its source only, its builders') own list, each in its own folder (`opes_app399.py`, applied to `phaistos_app.py` by
  `release399.py`); on Opes's page (`opes_page399.py`, `opes_page399.js`) each says where it comes from and has its own keys, and a
  work in Made in Opes gains its film from Day to Night (FFmpeg) and its picture opened in Krita. `words399.py` holds their words in
  the seven other lists, `lines399.py` one line of What is new in the eight languages. `t_opes399.py` tests the computer app's side
  (with a stand-in server; with `--real`, glTF Transform got from npm for real), `t_opes399.js` the page, by Day and by Night.
- `passes/phaistos_400` (Phaistos 4.00, 29 December 2026): the Quiet Screen all round, at her answer of how its places become
  navigable ("Views first, then 3D"). The lake of the four quiet scenes was rendered all round in Blender from three spots (the
  middle of the lake, by the island, by the wooded point), by Night and by Day, on GitHub's machines (Ingenium's ring tools); each is
  scaled to 12288 wide (`scale_ring400.py`; WebP holds no picture over 16383) and carried beside the page as WebP
  (carried-ing-quiet-place-lake.txt, _lake_b.txt, _lake_c.txt, each named in the page with its size and fingerprint). `qs_ring400.py`
  lets the screen turn all the way round; `qs_spots400.py` puts a small light on the water toward each other spot, which takes the boat
  there; `places400.py` wires the spots and the pictures (and lays in the ancient cities by Day, once rendered: none yet).
  `phaistos400.py` makes the page, `release400.py` writes it and its three files into the four repositories, `lines400.py` holds
  one line of What is new in the eight languages, and `t_qs400.js` tests the screen by Day and by Night.
- `passes/phaistos_401` (Phaistos 4.01, 29 December 2026): a quieter rest, at the owner's words ("Performance on every device: no
  heat, no fans, no battery drain, no lag (all apps)", 28 December). While Clepsydra runs, the time in the top bar is painted every
  second; since 3.98 the sky and the day wrote the time's sky sign and title again at each of those seconds, which woke the page at
  rest too. `page401.json` holds the one change to the page's sky and the day: each part is written only when it changes. The
  countdown's numbers (on Clepsydra's timer key and on its own page) also change every second, and Phaistos's watcher of the whole
  page set its whole dressing of the page going again for each of them; their changes are now passed over, and every other change
  is dressed as before. The pass also brings the change held since 3.96: the Golden Tripod's live fire and Fabrica's two bead
  drawings ask the device for its power-saving graphics chip, as every other 3D drawing in Phaistos already did (the look does not
  change). That fire burns only in the simpler tripod, which Home shows where its 3D tripod cannot be drawn. `phaistos401.py` makes
  the three changes, checks that every WebGL drawing in the page asks for the power-saving chip, and adds two lines of What is new
  in the eight languages (`lines401.py`, `en_us401.json`); `release401.py` writes the version lines. `t_rest401.js` counts the
  page's wakes at rest with Clepsydra running (with `--before`, beside 4.00's), and checks the sky sign, the 3D tripod, then the
  fire's request by Day and by Night on a second visit as from a device that cannot draw the 3D tripod, and What is new in every
  language; `t_sky401.js` checks the sky and the day again, as `t_sky398.js` did.
- `passes/phaistos_402` (Phaistos 4.02, 29 December 2026): the Quiet Screen's ancient cities by Day. Alexandria, Thebes, Babylon,
  Tenochtitlan, Angkor, a Minoan town and Numenor were rendered by Night only, so by Day their Night picture stood under a day sky;
  each was rendered again in Blender by daylight on GitHub's machines (Ingenium's day tools), on the very rows of its Night picture.
  `places402.py` lays each Day picture (WebP) and its sun into its city's block, `phaistos402.py` makes the page, `release402.py`
  writes it into the four repositories, `lines402.py` holds one line of What is new in the eight languages, and `t_days402.js` checks
  that each city carries its Day picture, the size of its Night one, by Day and by Night, with no page error.
- `passes/phaistos_403` (Phaistos 4.03, 29 December 2026): the Quiet Screen's real sky. Its painted clouds give way to a real photograph
  of fair-weather cumulus (Kloofendal 48d, Poly Haven, CC0), all round the horizon: by Day in Phaistos's own sky colours or in the
  photograph's true colours (her choice in the screen's panel: Sky, Day sky), by Night moonlit, in front of the moon and hiding the stars
  behind it. `sky/` holds the picture (no pixel in purple's hues: `no_purple_sky.py`), its measures and `patch_qs52_sky.py`;
  `phaistos403.py` makes the page (the patch, Phaistos's own sky colours and its purple guard, the panel's words in the eight languages),
  `release403.py` writes it into the four repositories, `lines403.py` holds one line of What is new, and `t_sky403.js` checks the four
  looks (both Day skies), the panel's choice and that no colour of the sky is in purple's hues.
- `passes/phaistos_404` (Phaistos 4.04, 29 December 2026): Babylon refined, across the water on Home. The city rendered again in
  Blender by `make/cities/babylon9.py` (the layout she approved kept): richer houses, and the sapphire night (a bluer moon; the gate,
  the friezes and the tower's shrine glowing softly blue). `phaistos404.py` lays its six planes (`make/renders/city`) into the page,
  makes the northern lights over the city faint (0.15) and the Milky Way richer, and keeps every colour the Quiet Screen draws out of
  purple's hues in every light of the hour (4.03's own tests found a faint lavender in the evening light); `release404.py` writes it
  into the four repositories, `lines404.py` holds one line of What is new, and `t_home404.js` checks the Home head in the four looks
  (`../phaistos_403/t_sky403.js` still checks the Quiet Screen's sky, now in the evening light too).
- `passes/phaistos_405` (Phaistos 4.05, 29 December 2026): the Quiet Screen 5.3. Opened for the very first time by Day, before its
  place's land had been unpacked, the Quiet Screen took the moon's light and the keys of the night and kept them; now, when the land
  arrives (the page's "qsc-land"), it chooses its light again and redraws if Day or Night changed. With 5.2's robustness (the sky's block
  looked for again until found; the Day sky's row always offered). `phaistos405.py` (the pass), `release405.py`, `lines405.py` (What is
  new), `t_first405.js` (the very first opening by Day and by Night).
- `passes/phaistos_406` (Phaistos 4.06, 29 December 2026): Blender 5.0, 5.1 and 5.2 on Opes, at the owner's words of Blender 5.0, 5.1
  and 5.2 beside the newest ("I want all of them added", 29 December). On a Mac with Apple silicon only, each is got from Blender's
  own site, checked against the fingerprint its makers list, and kept as its own copy, in its own folder with its own settings and
  add-ons, so a scene opens in the Blender that made it (`blenders406.py`, applied to `phaistos_app.py` by `release406.py`); on Opes's
  page (`opes_page406.py`) each has its own row and keys, shown only where the computer app lists it. `phaistos406.py` makes the
  page, `words406.py` holds their words in the seven other lists, `lines406.py` one line of What is new in the eight languages.
  `t_blenders406.py` tests the computer app's side (with stand-in Blenders; with `--real`, Blender 5.0.1 for Linux got for real),
  `t_opes406.js` the page, by Day and by Night.
- `passes/phaistos_408` (Phaistos 4.08, 30 December 2026): the chosen tab, a conversation's title and the memory gauge rise under
  the pointer, the owner's choice B on the preview of the keys that only changed colour ("B, like other tabs"; "I approve of the
  preview, please build it into the app", 29 December). Each is calm at rest, rises 2 pixels with a deeper shadow and seats 1 pixel
  when pressed: the chosen tab keeps its own face, ink and underline; the title rises on a plate of an unchosen tab's face, edge and
  shadow, and still renames when pressed; as in the preview, the plate hugs the title's words, so on Chat the title no longer
  stretches across its bar, and every other key in the bar stays where it was; the gauge rises on the same face, its words in the
  ink an unchosen tab takes under the pointer, and still opens its Context card. By Day and by Night in every palette (Blush by
  Night in its wine); Minimal motion and less motion keep the shadows without the movement; Flat depth keeps Phaistos's flat
  shadows; a touch screen shows the press only. Built on 4.07 as it was released. `keys408.py` (the style), `phaistos408.py` (the
  pass), `lines408.py` (What is new in the eight languages), `release408.py`; `t_keys408.js` moves a real pointer over each key in
  Sky, Blush and Peach, by Day and by Night, against the preview's own values (`expected408.json`).
- `passes/phaistos_409` (Phaistos 4.09, 30 December 2026): the name on the browser page in the logo's gold. Her words: "The Phaistos
  title is written in white on the web browser page instead of the gold colour of the logo, please fix that". The name PHAISTOS
  beside the Phi at the head of the browser page took the strip's ink (near white by Night, a deep blue by Day); it now takes the
  very gold of Phaistos's name beside the Phi in the side bar (the same gradient of the metal's own colours, so it follows the metal
  chosen in Display), with the same fine edge and soft shadow, in every palette, by Day and by Night. The name stays a name, never a
  key: Phaistos marks a button whose face holds gold as a gold key, and the style keeps that border and raised shadow off it.
  `phaistos409.py` (the style and the pass), `lines409.py` (What is new in the eight languages), `release409.py`; `t_bname409.js`
  (32 checks in Sky, Blush and Peach, by Day and by Night, under the pointer, and with another metal; the 4.08 page fails them).

## make/: the build that takes in a newer Ingenium (optional)

Phaistos was first made from Ingenium's Gift edition, its baby, as the owner said. `make/` holds the tools that made it, from 3.0
to 3.85, with everything of Phaistos's own they hold: its looks, its icons, its renders, scenes and cities, its What's new and its
purple guard. Running them again is the one step that reads Ingenium, and it is never required: it takes in a newer Ingenium.

    python3 make/make_phaistos.py --ingenium <Ingenium-Mac-Mini/source/build> <ingenium_gift.html> <phaistos.html>

It reads Ingenium's Gift edition, and from Ingenium's build folder its languages and editions, three of its modules, its Quiet
Screen's places, palettes and La Citadelle's pictures, its Cambridge recording, the Phi of Opes and the Clavis it carries. Without
`--ingenium` it stops at once and says so.

Two things to know before running it:

1. Phaistos 3.86 and 3.87 were made by changes to these tools that were never pushed to any repository, from an Ingenium Gift
   edition (8.92) that was never published. So `make/` was the 3.85 build. Later the same day those changes came here: the
   notices, the street of Babylon (`scenes/`), What's new, `heads/` (the heads before their cities with their twelve instruments,
   as 3.87 carries them), and `make_phaistos.py` and `phaistos_papers.py`, each merged line by line with this folder's own changes
   of that day (both compile; neither has been run again since). The note below is as it was written before they came. Tried on 27 December 2026 with Ingenium 8.91's Gift
   edition, it stops at its own guard that keeps Ingenium's name out of the street of Babylon: the copy of the street here
   (`make/scenes/babylon.html.gz`, updated with Ingenium 8.91's sources for Phaistos 3.86) carries a comment that names Ingenium.
   The same tools did the same where they were. So taking in a newer Ingenium starts by bringing these tools up to the work of 3.86
   and 3.87 (the Quiet Screen 5.0 with its quiet scenes, and the heads before their cities with their instruments), carried over
   from the current page.
2. Three other tools here read Ingenium's repositories for the same kind of optional step: `refresh_apps.py` (Phaistos's computer
   apps made again from Ingenium's newer launcher), `make_ios.py` (the iPhone and iPad project made again from Ingenium's) and
   `phaistos_papers.py` (Phaistos's notices made again from Ingenium's). Each Phaistos repository keeps what they last gave it.

`make/carried.py` is Phaistos's own copy of the code that keeps a page's large blocks in files beside it. It is newer than
`tools/carried.py` in each repository (it can also keep the Clavis Phaistos carries beside the page), and `make_phaistos.py` loads
it from here.

## rig/: Phaistos's own checks

Each runs on GitHub's Macs, on this repository's own page, by its workflow in `.github/workflows`, when its folder or its workflow
changes, or when it is started by hand. Until 27 December 2026 they ran in Ingenium's repository.

- `passes/phaistos_410` (Phaistos 4.10, 30 December 2026): the heads' instruments in the dark red palette's own colours, the armillary
  sphere set back and moving, Babylon's gate in the Quiet screen's blue. Her words: "The 3D instruments of Phaistos do no take the
  colour palette of the Blush/Dark red colour theme"; of a first rose version by Day: "please only keep the midnight blue and dark red
  colours for both Day and Night mode"; and: "the Armillary sphere is too up close and is too rigid and zoomed in. The blue of the
  Babylon city gate looks off and a different shade from the one of the Quiet Screen page." `inst410.py` (inside the heads' live
  instruments: a deep garnet and a wine enamel in the dark red palette by Day and by Night; the water clock's water clearer; the
  armillary framed back, its rings drifting), `gate410.py` (the glazed blue of Home's and Mentes's Babylon, and of their still
  pictures, moved by Day to the walk's blue as measured: hue 216, saturation 0.73), `phaistos410.py`, `lines410.py`, `release410.py`.
  A water clock made anew in Blender waits for her choice (`make/heads/instruments/previews/ipv_waterclock2.py`).
- `passes/phaistos_411` (Phaistos 4.11, 30 December 2026): the water clock made in Blender, a true gold and a true dark red. Her words:
  "Please build the new water clock into the Phaistos app but you are regressing the other designs. The gold and the overall cards are
  all crappy looking ... The gold is too faded and the red is now pink what even is this???" The live instruments' colours were given
  as sRGB but read by the page's three.js as linear, which faded the gold and pinked the garnet: `inst411.py` converts them (the gold
  0xd9a441, its paler 0xe2bb63, the bronze 0xc27a3c; the garnet's texture darker and without its pink sheen; the wine enamel 0x4a0d1e),
  and makes the water clock the very pictures rendered in Blender (`make/heads/instruments/previews/ipv_waterclock2.py`, warmer gold
  WC_GOLD 1.0,0.64,0.22) before the head's own picture, at six levels (none to five models chosen), in each palette by Day and by Night;
  a press runs the stream a level higher for three and a half seconds of the clock and names the model. `pics411.py` (the 24 renders
  as WebP), `phaistos411.py`, `lines411.py`, `release411.py`, `t_wc411.js` (25 checks).
- `mac_phaistos/` (`mac-home-probe.yml`): is the golden tripod drawn on Phaistos's Home in a Mac's web view?
- `mac_right/` (`mac-right-probe.yml`): what the Mac's web view does with a right press on a sticky note.
- `mac_speed/` (`mac-speed-probe.yml`): how long a page change takes on an Intel Mac and on one with Apple silicon.
