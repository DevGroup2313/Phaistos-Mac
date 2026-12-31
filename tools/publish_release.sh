#!/bin/bash
# INGENIUM  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
#
# Puts finished apps on the repository's Releases page, under the one release
# "<app name> for <platform> (latest build)", replacing older copies of the
# same files.
#   tools/publish_release.sh <platform> <file> <name on the Releases page> [<file> <name> ...]
# The app's name comes from APP_NAME (the workflow reads it from app.json).
set -euo pipefail
if [ $# -lt 3 ] || [ $((($# - 1) % 2)) -ne 0 ]; then
  echo "usage: publish_release.sh <platform> <file> <name> [<file> <name> ...]" >&2
  exit 2
fi
PLATFORM="$1"; shift
TAG="latest"
APP="${APP_NAME:-Phaistos}"
# 28 December 2026: its name carries the version and the day of this build, so the newest build is seen as the newest at once (the owner,
# of Ingenium's release, whose name had no version and whose date was its first: "the Ingenium new builds are still not on GitHub").
_VF="${INGENIUM_VERSION:-${INGENIUM_BUILD:-${LARES_BUILD:-}}}"
_V=""; [ -z "$_VF" ] || _V=" $(printf '%s' "$_VF" | cut -d. -f1-2)"
_DAY="$(( 10#$(date -u +%d) )) $(LC_ALL=C date -u +%B) $(date -u +%Y)"
TITLE="$APP$_V for $PLATFORM (latest build, $_DAY)"
NOTES_FILE="${RUNNER_TEMP:-/tmp}/notes.md"

git tag -f "$TAG" "$GITHUB_SHA"
if ! git push -f origin "refs/tags/$TAG"; then
  echo "(the tag could not be moved, so the release stays where it is; the files are still replaced)"
  git tag -d "$TAG" > /dev/null 2>&1 || true
fi
if ! gh release view "$TAG" > /dev/null 2>&1; then
  gh release create "$TAG" --title "$TITLE" --notes "Building..." --latest \
    || { git fetch -q origin "refs/tags/$TAG:refs/tags/$TAG" 2>/dev/null || true; gh release view "$TAG" > /dev/null 2>&1; } \
    || { echo "::error::the release '$TAG' could not be made"; exit 1; }
fi
echo "### Published to Releases" >> "$GITHUB_STEP_SUMMARY"
# R74: files this build no longer makes (OBSOLETE, names separated by spaces)
# are taken off the release, so an old copy is never mistaken for a new one
for gone in ${OBSOLETE:-}; do
  if gh release delete-asset "$TAG" "$gone" -y > /dev/null 2>&1; then echo "* Removed the retired file $gone" >> "$GITHUB_STEP_SUMMARY"; fi
done
THIS_RUN=""
while [ $# -gt 0 ]; do
  FILE="$1"; NAME="$2"; shift 2
  if [ "$(basename "$FILE")" != "$NAME" ]; then cp "$FILE" "${RUNNER_TEMP:-/tmp}/$NAME"; FILE="${RUNNER_TEMP:-/tmp}/$NAME"; fi
  ok=0
  for i in 1 2 3 4; do
    if gh release upload "$TAG" "$FILE" --clobber; then ok=1; break; fi
    echo "upload attempt $i failed; trying again"; sleep $((i * 20))
  done
  [ "$ok" = 1 ] || { echo "::error::$NAME could not be uploaded"; exit 1; }
  THIS_RUN="$THIS_RUN$NAME"$'\n'
  case "$NAME" in *-Setup.exe) SETUP_MB=$(( ($(wc -c < "$FILE") + 524288) / 1048576 )) ;; esac
  URL="https://github.com/${GITHUB_REPOSITORY}/releases/latest/download/${NAME}"
  echo "Published: $URL"
  echo "* [$NAME]($URL)" >> "$GITHUB_STEP_SUMMARY"
done

# R70: the Mac release holds two apps (Intel, Apple silicon), built one after
# the other; each keeps its own build line (INGENIUM_CHIP names the app)
PREV="$(gh release view "$TAG" --json body --jq .body 2>/dev/null || true)"
WHO="${INGENIUM_CHIP:-$PLATFORM}"
BUILDS="$(printf '%s\n' "$PREV" | grep '^\* Build ' | grep -v -F "($WHO)" || true)"
if [ -n "${INGENIUM_VERSION:-}" ]; then
  BUILDS="$(printf '%s\n%s\n' "$BUILDS" "* Build **${INGENIUM_VERSION}** ($WHO), from \`${GITHUB_SHA:0:7}\`" | sed '/^$/d' | sort)"
fi
# 29 December 2026 (her rule: each device's newest build, named "<App> <version or build> for <device> (<date>)"): while the two kinds
# of Mac hold builds of different versions, the name gives each with its own, this build's first: "Ingenium 9.06 for Intel Macs, and
# 9.04 for Apple silicon Macs (latest build, ...)". Until now it took the version of whichever build came last, so it read 9.06 while
# the Apple silicon file was still 9.04. When both are of one version, it stays "Ingenium 9.06 for Mac (latest build, ...)".
_T=""
while IFS= read -r b; do
  bp="$(printf '%s' "$b" | sed -n 's/^\* Build \*\*[^*]*\*\* (\([^)]*\)).*/\1/p')"
  bv="$(printf '%s' "$b" | sed -n 's/^\* Build \*\*\([^*]*\)\*\*.*/\1/p' | cut -d. -f1-2)"
  [ -n "$bp" ] && [ -n "$bv" ] && [ "$bp" != "$WHO" ] || continue
  [ " $bv" = "$_V" ] || _T="$_T, and $bv for $bp Macs"
done <<< "$BUILDS"
if [ -n "$_T" ] && [ "$PLATFORM" = "Mac" ] && [ "$WHO" != "$PLATFORM" ]; then TITLE="$APP$_V for $WHO Macs$_T (latest build, $_DAY)"; fi
ALL="$( (gh release view "$TAG" --json assets --jq '.assets[].name' 2>/dev/null || true; printf '%s' "$THIS_RUN") | sed '/^$/d' | sort -u)"
# 29 December 2026: each Mac zip's size is read from the release itself (in GitHub's units, as its list of files shows them), with
# the room a Mac needs to unpack it: the zip, plus the app it unpacks, rounded up to the next half GB. Measured on 29 December
# 2026 from the zips' own lists of files: an app-only zip unpacks to 1.6 to 1.8 times its size (2.6 to 2.8 times in all with
# the zip) and a copy with models to about 1.23 times (2.23 in all), so the room is 2.9 or 2.4 times the zip. The notes had said "about 30 MB" for the app alone when it was about 450 MB, and named no room
# at all. A Mac without room fails the download in every browser, and Archive Utility then says "Error 640", which is macOS's code
# for "There isn't enough space" (NSFileWriteOutOfSpaceError); the owner met both on 29 December 2026.
SIZES="$(gh release view "$TAG" --json assets --jq '.assets[] | "\(.name)\t\(.size)"' 2>/dev/null || true)"
size_note() {
  local b; b="$(printf '%s\n' "$SIZES" | awk -F '\t' -v n="$1" '$1 == n { print $2; exit }')"
  [ -n "$b" ] || return 0
  awk -v b="$b" -v k="$1" 'BEGIN {
    if (b < 1000 * 1048576) d = sprintf("%d MB", int(b / 1048576 + 0.5)); else { d = sprintf("%.1f", b / 1073741824); sub(/\.0$/, "", d); d = d " GB" }
    f = (k ~ /-with-models\.zip$/) ? 2.4 : 2.9; r = b * f / 500000000; n = int(r); if (n < r) n++; if (n < 2) n = 2
    g = sprintf("%.1f", n * 0.5); sub(/\.0$/, "", g)
    printf ": about %s to download; unpacking it needs about %s GB of free space", d, g }'
}
{
  echo "$APP for $PLATFORM, built from \`${GITHUB_SHA:0:7}\` on branch \`${GITHUB_REF_NAME}\`."
  echo
  if [ -n "$BUILDS" ]; then
    echo "The build number the app shows in About:"
    echo
    printf '%s\n' "$BUILDS"
    echo
  fi
  echo "| File | What it is | How to install |"
  echo "| --- | --- | --- |"
  while IFS= read -r n; do
    [ -n "$n" ] || continue
    case "$n" in
      # 4.13: Phaistos Full, first, so the rows below never take its files for the Master edition's
      *-Full-Mac-Intel.zip) echo "| $n | **Phaistos Full** for Intel Macs$(size_note "$n"): the same Phaistos without the Author Studio and Selling these pages, for the people you give it to. It is Phaistos itself (the same name and data), so on a Mac that has the Master edition it takes its place. | As for the Intel Mac. |" ;;
      *-Full-Mac-Apple-Silicon.zip) echo "| $n | **Phaistos Full** for Macs with Apple silicon$(size_note "$n"): the same Phaistos without the Author Studio and Selling these pages, for the people you give it to. It takes the Master edition's place on a Mac that has it. | As for the Intel Mac. |" ;;
      *-Full-Setup.exe) echo "| $n | **Phaistos Full** for Windows 10 and 11: the same Phaistos without the Author Studio and Selling these pages, for the people you give it to. It installs as Phaistos (the same name and data), so on a PC that has the Master edition it takes its place. | Double-click it, as for ${APP}-Setup.exe. |" ;;
      *-Full-Android-Fire.apk) echo "| $n | **Phaistos Full** for Fire tablets and Android: the same Phaistos without the Author Studio and Selling these pages, for the people you give it to. It installs over the Master edition (the same app and key). | As for ${APP}-Android-Fire.apk. |" ;;
      *-Full-iPhone-iPad-unsigned.ipa) echo "| $n | **Phaistos Full** for iPhone and iPad, unsigned: the same Phaistos without the Author Studio and Selling these pages, for the people you give it to. | As for ${APP}-iPhone-iPad-unsigned.ipa. |" ;;
      *-Mac-Intel.zip) echo "| **$n** | **Start here** for Intel Macs (macOS 13.3 or newer): the app alone$(size_note "$n"). The first time it opens, it downloads its two models (about 2 GB, once); a broken download carries on where it stopped. | Unzip it in Downloads (not in Applications) and drag the app to Applications. The first time, right-click it and choose Open (on macOS 15, open System Settings, Privacy and Security, and choose Open Anyway). MACOS_IF_BLOCKED.txt has the details. |" ;;
      *-Mac-Intel-with-models.zip) echo "| $n | The same Intel Mac app with its two models inside, for a Mac without internet$(size_note "$n"). | As above. |" ;;
      *-Mac-Apple-Silicon.zip) echo "| **$n** | **Start here** for Macs with Apple silicon (M1 and later, such as a Mac mini; macOS 13.3 or newer): the app alone$(size_note "$n"); its engine uses the graphics chip. The first time it opens, it downloads its two models (about 2 GB, once). | As for the Intel Mac. |" ;;
      *-Mac-Apple-Silicon-with-models.zip) echo "| $n | The same Apple silicon app with its two models inside, for a Mac without internet$(size_note "$n"). | As above. |" ;;
      *-Setup.exe) echo "| **$n** | **Start here** for Windows 10 and 11: the installer${SETUP_MB:+, about $SETUP_MB MB}. It needs nothing on the PC (no Python, no administrator password). The first time the app opens, it downloads its two models (about 2 GB, once). | Double-click it. If SmartScreen warns, choose More info, then Run anyway. It installs at once and puts ${APP} on the Desktop and in the Start menu; Settings, Apps can remove it. Run a newer one to update. |" ;;
      *-Windows-with-models.zip) echo "| $n | The same installer with the two models beside it (about 2 GB), for a PC without internet | Unzip it and double-click ${APP}-Setup.exe inside. |" ;;
      *-Windows-portable.zip) echo "| $n | ${APP}.exe, one file that needs no installing. It opens more slowly, because it unpacks itself each time. | Unzip it and double-click ${APP}.exe. It downloads its models the first time it opens. |" ;;
      *) echo "| $n | | |" ;;
    esac
  done <<< "$ALL"
  echo
  case "$PLATFORM" in
    Mac*) echo "**If the download or the unzipping fails:** Archive Utility's \"Error 640\" is macOS's code for \"There isn't enough space\", and a download that stops partway in every browser can have the same cause. See what is free in System Settings, General, Storage. Delete the half-finished download, empty the Bin, free some space and try again. Unzip in Downloads, then put the zip in the Bin once the app is in Applications."; echo ;;
    Windows*) echo "**If the download fails:** a download that stops partway in every browser can mean the PC is short of free space. See what is free in Settings, System, Storage. Delete the half-finished download, empty the Recycle Bin, free some space and try again."; echo ;;
  esac
  echo "The app runs its models on this computer with no connection. Each build was tested before it was published: the app's own engine answered a question with a built-in model. Ingenium's stronger models (Magister, Faber) install from the app's Models page."
} > "$NOTES_FILE"
gh release edit "$TAG" --title "$TITLE" --notes-file "$NOTES_FILE" --latest

# 28 December 2026: GitHub shows a release under the day it was first published, though its files are replaced at every build, so the
# Releases page and the repository's front page showed a day weeks old. The first build of each day publishes it again (a draft for a
# moment, then published and marked the latest, as before), so the day shown is the newest build's. The links to its files stay the same.
RID="$(gh api "repos/$GITHUB_REPOSITORY/releases/tags/$TAG" --jq .id 2>/dev/null || true)"
PUB="$(gh api "repos/$GITHUB_REPOSITORY/releases/tags/$TAG" --jq .published_at 2>/dev/null || true)"
if [ -n "$RID" ] && [ "${PUB:0:10}" != "$(date -u +%Y-%m-%d)" ]; then
  if gh api -X PATCH "repos/$GITHUB_REPOSITORY/releases/$RID" -F draft=true > /dev/null 2>&1; then
    back=0
    for i in 1 2 3 4 5 6; do
      if gh api -X PATCH "repos/$GITHUB_REPOSITORY/releases/$RID" -F draft=false -f make_latest=true > /dev/null 2>&1; then back=1; break; fi
      echo "the release could not be published again (attempt $i); trying again"; sleep $((i * 5))
    done
    if [ "$back" = 1 ]; then
      echo "* The release \"$TITLE\" is shown under today's date" >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
    else
      echo "::error::The release '$TAG' was left as a draft: on the Releases page, open it and press Publish release"; exit 1
    fi
  fi
fi
