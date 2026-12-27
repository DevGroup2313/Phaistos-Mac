#!/bin/bash
# Babylon's lights of the day: each one a set of settings for babylon7.py (the city the same shapes in every one)
#   lights.sh test <name>...   a quick head render of each, to judge
#   lights.sh pano <name>...   the head's band, 8192 by 656 (51.2 pixels to a degree), latitude -3.2..9.6
cd "$(dirname "$0")"
BL=/home/user/tools/blender-4.5.17-linux-x64/blender
light() {
  case "$1" in
    morning)   echo "day   SUNAZ=-112 SUNEL=12 SUNSTR=3.6 SUNCOL=1.0,0.88,0.76 SKYSTR=0.26 DUST=1.4 EXPO=0" ;;
    midday)    echo "day   SUNAZ=116 SUNEL=31 SUNSTR=4.2 SKYSTR=0.30 EXPO=0" ;;
    afternoon) echo "day   SUNAZ=92 SUNEL=13 SUNSTR=3.7 SUNCOL=1.0,0.82,0.63 SKYSTR=0.30 DUST=2.4 EXPO=0.04" ;;
    evening)   echo "dusk  SUNAZ=114 SUNEL=4.5 SUNSTR=2.9 SUNCOL=1.0,0.70,0.58 SKYSTR=0.45 DUST=3.0 WINFRAC=0.16 WINSTR=2.2 LAMPK=0.35 FLAME=10 EXPO=0.2" ;;
    moonrise)  echo "night SUNAZ=-6 SUNEL=22 SUNSTR=0.32 WINFRAC=0.62 WINSTR=3.2 WINCOL=1.0,0.36,0.07 LAMPK=1.0 EXPO=0.6" ;;
    moonlight) echo "night SUNAZ=140 SUNEL=28 SUNSTR=0.65 WINFRAC=0.62 WINSTR=2.4 LAMPK=0.75 EXPO=0.6" ;;
    deepnight) echo "night SUNAZ=140 SUNEL=28 SUNSTR=0.45 WINFRAC=0.24 WINSTR=2.4 LAMPK=0.7 EXPO=0.5" ;;
  esac
}
what="$1"; shift
for n in "$@"; do
  set -- $(light "$n"); mode="$1"; shift
  if [ "$what" = test ]; then
    env "$@" $BL -b -P babylon7.py -- out7/lights/test/$n.png 1127 446 40 $mode head > out7/lights/test/$n.log 2>&1
  else
    env "$@" LATMIN=-3.2 LATMAX=9.6 $BL -b -P babylon7.py -- out7/lights/pano/b7_$n.png 8192 656 128 $mode pano > out7/lights/pano/$n.log 2>&1
  fi
  echo "DONE $what $n $(date +%T)"
done
