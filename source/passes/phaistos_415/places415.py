"""places415.py : each new picture's middle (where the head looks) and the buildings a reader can press, in the picture's own 1127 by 470
points; the names and lines are those the page already carries in its eight languages (the places of 3.85), for the buildings that stand in
the new pictures."""
GATE = {"f": [716, 252], "places": {"gate": [486, 76, 948, 420], "way": [0, 330, 486, 470]}}
TOWER = {"f": [655, 225], "places": {"ziggurat": [470, 40, 828, 262], "quffa": [548, 356, 912, 420]}}
ATHENS = {"f": [640, 300], "places": {"propylaia": [60, 318, 218, 392], "promachos": [294, 312, 316, 362], "erechtheion": [406, 316, 518, 350], "parthenon": [536, 244, 790, 342],
                                      "lykabettos": [792, 244, 1000, 344], "acropolis": [100, 340, 1046, 452]}}
PHAROS = {"f": [640, 250], "places": {"palaces": [160, 294, 505, 386], "caesareum": [442, 248, 652, 398], "grainship": [182, 262, 306, 424], "pharos": [652, 70, 760, 350], "isis": [1058, 318, 1127, 372]}}
PICS = {"summit": {"sky_day": ("babylon_sky_day", GATE), "sky_night": ("babylon_sky_night", GATE), "blush_day": ("babylon_blush_day", TOWER), "blush_night": ("babylon_blush_night", TOWER)},
        "ridge": {"sky_day": ("athens_sky_day", ATHENS), "sky_night": ("athens_sky_night", ATHENS), "blush_day": ("athens_blush_day", ATHENS), "blush_night": ("athens_blush_night", ATHENS)},
        "sea": {"sky_day": ("pharos_sky_day", PHAROS), "sky_night": ("pharos_sky_night", PHAROS), "blush_day": ("pharos_blush_day", PHAROS), "blush_night": ("pharos_blush_night", PHAROS)}}
