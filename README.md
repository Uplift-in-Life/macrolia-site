# macrolia.app

Static website for the Macrolia app, served by GitHub Pages from `docs/` on `main`.

Rebuild after changing texts or images (needs Python 3 + Pillow):

    python3 build.py <play-listing dir> <brand dir> data

`data/policy_<lang>.json` is the `policy` object from the app's `strings/<lang>.json` (Privacy Policy and Terms of Use), one file per language, so every language shows its own legal texts.

The home page (Bulgarian in `N` in build.py, the other 13 languages in `texts_i18n.py`) uses app screens from `assets/shots/<lang>/`,
rendered with the app's preview (`./gradlew --offline -p preview shots --args=site`, local "site-*"
scenes) and cropped to 600×1154 WebP. `JANUARY = False` keeps the founder story out of the published site until the company exists (January 2027).

## Videos (`data/videos.json`)

The home page shows the video brochure under the hero and the "Macrolia в живота" stories below the target groups,
per language. `data/videos.json` lists ONLY videos Jordanka approved; a language without one shows no slot. Each entry
needs `assets/video/<file>.mp4` (720×1280 H.264, `+faststart`) and `<file>.jpg` (poster, no text that clashes with
the hero), plus the language's `vid` texts in `N` / `NX`. The page loads only the poster; the video file loads after a
tap. A new version always gets a new file name (phones cache). For a preview with candidates, point
`MACROLIA_VIDEOS` at another JSON file and build into a copy of the repo; never commit unapproved videos (the repo is public).
upliftinlife.com plays the same files from macrolia.app (its `MACROLIA_VIDEO` in build.py).

## The app's remote settings (`app-config.json`)

The Macrolia app reads https://macrolia.app/app-config.json at every start (and at most every 6 hours) and keeps the
last good copy for when there is no internet. Edit `data/app-config.json` (and its copy `docs/app-config.json`, or
run build.py), merge into `main`, and GitHub Pages serves it within minutes. No app update is needed.
What each field does is described in the app repo, `app/src/common/kotlin/app/macrolia/data/Remote.kt`:
`server` (AI server address), `off` ("ai", "packs", "partner"), `minVersion` / `recVersion` (update dialogs),
`banner` (Home message, every text approved by Jordanka first), `review` (Google Play rating sheet), `foods`
(corrections of built-in products). A file that is not valid JSON is ignored by the app (the old copy stays).
