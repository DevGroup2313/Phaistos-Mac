# The ancient cities for Phaistos's page headers (work in progress)

Each city is a real 3D model built by a script in Blender and rendered with Cycles, a renderer that traces light physically. The page
shows the finished still picture, so the detail costs the devices nothing.

- `tex_gen.py`: the textures no library has (the Ishtar Gate's glazed brick with its bulls, dragons and rosettes; a date palm's frond and bark).
  `python3 tex_gen.py tex`
- `babylon.py`: Babylon for the Mentes header (the Ishtar Gate, the walls and moat, the Processional Way, courtyard houses, palms, the
  terraced gardens, Etemenanki, the Euphrates). `blender -b -P babylon.py -- out.png 2560 692 160 day`
- `make_preview.py`: a one-file preview page of a render. `python3 make_preview.py out.png preview.html`

Needs Blender 4.5 LTS (download.blender.org, blender-4.5.17-linux-x64) and these Poly Haven assets (public domain, CC0) in
`/home/user/tools/assets`: textures clay_block_wall, clay_plaster, brown_mud_dry, coast_sand_01 (1k JPG: diff, nor_gl, rough, saved as
`<name>_diff.jpg`, `<name>_nor.jpg`, `<name>_rough.jpg` under `tex/`), and the sky kloofendal_48d_partly_cloudy_puresky (2k HDR).
These are reconstructions: where no source records a detail, they follow common reconstructions.

## Babylon across the water, on Home's welcome card (Phaistos 3.35)

The city seen from the river, 5 m over the water and 150 m from its quay: the brick quay with its steps and boats, houses of three and
four storeys climbing behind it, the Ishtar Gate, Etemenanki, the Hanging Gardens, the palace and the river walls. It is rendered as a
wide band (160 degrees across) by day and by night, and pool.js draws it behind Home's water and the tripod.

- `tex7.py`: the Ishtar Gate's glazed bricks (colour, relief and shine). `python3 tex7.py tex7`
- `b7lib.py`: the materials and parts the city is built from (plaster, mud brick, the gate's glaze, palms, the scanned models).
- `babylon7.py`: the city. `blender -b -P babylon7.py -- out.png 8192 656 128 day pano` (and `night`; `head` renders the card's own
  framing to judge).
- `lights.sh`: the lights of the day, each a set of settings for babylon7.py. `./lights.sh pano midday moonlight` renders the two
  bands Home carries (into `out7/lights/pano`).
- `exr2npy.py`: a band's depth as an array. `blender -b -P exr2npy.py -- b7_midday_depth_0001.exr b7_midday_depth.npy`
- `pack_city.py`: the two bands packed as grey planes into `renders/city` (brightness and colour by day and by night, the coverage and
  the nearness), with every pixel kept out of purple's hues.
  `python3 pack_city.py b7_midday.png b7_moonlight.png b7_midday_depth.npy b7_midday.json ../renders/city 4096`

The scanned models are Poly Haven's (public domain, CC0), in `/home/user/tools/assets/models/<name>/<name>.blend`: island_tree_01,
island_tree_02, tree_small_02, othonna_cerarioides, searsia_burchellii, ceramic_pot and planter_pot_clay. The textures are the four above.

## Babylon refined (Phaistos 4.04, 29 December 2026)

Her words, of the city she saw before: "Your preview is in the right direction so please continue to refine Babylon with richer houses,
moving the gardens and creating the night version of this beautiful sapphire city". She approved the previews ("Release Babylon 4.04").

- `babylon9.py`: the city of `babylon7.py` (its layout kept: every new detail draws from its own random sequence, `RR`), with richer
  houses (more colours of plaster, painted door frames and lower bands, friezes of blue glazed brick edged in white, ivy falling from the
  roofs as one mesh of its own with its UVs, gardens and pergolas on the roofs) and the sapphire night (`GLAZEGLOW`: the glazed brick,
  the friezes and the tower's shrine glowing softly in their own blue).
- The two bands Home carries, rendered with it at 8192 by 656 (latitude -3.2 to 9.6, 128 samples):
  midday `SUNAZ=116 SUNEL=31 SUNSTR=4.2 SKYSTR=0.30 EXPO=0 ... day pano`; the sapphire night `SUNAZ=140 SUNEL=28 SUNSTR=0.95
  MOONCOL=0.46,0.62,1.0 NIGHTSKY=0.010,0.022,0.065 GLAZEGLOW=0.45 WINFRAC=0.55 WINSTR=2.4 LAMPK=0.75 EXPO=0.7 ... night pano`;
  then `exr2npy.py` and `pack_city.py` into `../renders/city` (406 KB in all).
