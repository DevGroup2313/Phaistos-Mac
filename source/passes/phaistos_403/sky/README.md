# The Quiet Screen's real sky in Phaistos (4.03, 29 December 2026)

Her words (29 December 2026): "the clouds are ugly and look fake", and before (14 December 2026): "All of the clouds looks fake and not
cloud-like at all. I want real proper clouds that move about on the sky". Her choice, from the preview: the app's own sky colours by
Day; then: "I want both options built in as choices for me to choose from at my leisure".

The sky is a real photograph of fair-weather cumulus (Kloofendal 48d Partly Cloudy, Pure Sky, by Poly Haven, CC0), all round the horizon.
By Day its clouds are drawn as photographed; its clear sky is in Phaistos's own sky colours (the look's hue, with the photograph's light
and shade) or in the photograph's true colours, as she chooses in the screen's panel (Sky, Day sky). By Night the same clouds are drawn
in the look's moonlit colours, in front of the moon, hiding the stars behind them. It drifts slowly, stands still when motion is held
still, and showers and rain still lay the overcast sheet over it. No colour of it is in purple's hues, in any of the four looks.

- `make_sky.py`: the band the screen shows, cut from the photograph's tone-mapped 8K JPG (`sky8192.json` beside it).
- `no_purple_sky.py`: Phaistos's copy of the picture, its deep blues moved out of purple's hues (`sky8192.webp`).
- `patch_qs52_sky.py`: the change to the screen; `../phaistos403.py` runs it on the page, then adds Phaistos's own sky colours by Day
  and its purple guard, the panel's words in the eight languages, and What is new.
