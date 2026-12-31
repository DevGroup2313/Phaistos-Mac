# Phaistos's editions

Every build of Phaistos is made into every edition below, in the same session (the working rule "Every edition follows every build", CLAUDE.md). The release that makes a build writes each row's new build here. A row marked behind or waiting is not done.

| Edition | Where it lives | Devices | Build | Made by | Checked by |
| --- | --- | --- | --- | --- | --- |
| Master (the owner's own) | `phaistos.html` in Phaistos-Mac, Phaistos-Windows, Phaistos-IOS and Phaistos-Fire-Tab, and each one's Releases | Mac, Windows, iPhone and iPad, Fire | 4.12 (31 December 2026); 4.13 waiting for its release | `source/passes/phaistos_4NN`, then each repository's build | the pass's tests; every Releases file downloads |
| Full (Phaistos Full: no Author Studio, no Selling these pages; the same name, id and data as Phaistos) | made by each build from that repository's `phaistos.html` (no copy kept); the Releases of Phaistos-Mac, Phaistos-Windows, Phaistos-IOS and Phaistos-Fire-Tab, as `Phaistos-Full-*` | Mac, Windows, iPhone and iPad, Fire | waiting: first made with 4.13's release | `tools/make_full.py` in each repository's build (the Author Studio taken out, the edition's mark set to full, What is new without the Master edition's own parts) | `source/passes/phaistos_413/t_editions413.js`; each build checks that its engine starts (Mac, Windows), that its id is the Master edition's, that its page says full (iPhone, Fire) and its key is the Master edition's (Fire); every Releases file downloads |
| Any other edition (gift, demo, public sample, committee demo) | to confirm with the owner | — | — | — | — |
