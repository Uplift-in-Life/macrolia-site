# macrolia.app

Static website for the Macrolia app, served by GitHub Pages from `docs/` on `main`.

Rebuild after changing texts or images (needs Python 3 + Pillow):

    python3 build.py <play-listing dir> <brand dir> data

`data/policy_<lang>.json` is the `policy` object from the app's `strings/<lang>.json` (Privacy Policy and Terms of Use), one file per language, so every language shows its own legal texts.

The home page (Bulgarian in `N` in build.py, the other 13 languages in `texts_i18n.py`) uses app screens from `assets/shots/<lang>/`,
rendered with the app's preview (`./gradlew --offline -p preview shots --args=site`, local "site-*"
scenes) and cropped to 600×1154 WebP. `JANUARY = False` keeps the founder story and the videos
(`assets/video/`) out of the published site until the company exists (January 2027).

## The app's remote settings (`app-config.json`)

The Macrolia app reads https://macrolia.app/app-config.json at every start (and at most every 6 hours) and keeps the
last good copy for when there is no internet. Edit `data/app-config.json` (and its copy `docs/app-config.json`, or
run build.py), merge into `main`, and GitHub Pages serves it within minutes. No app update is needed.
What each field does is described in the app repo, `app/src/common/kotlin/app/macrolia/data/Remote.kt`:
`server` (AI server address), `off` ("ai", "packs", "partner"), `minVersion` / `recVersion` (update dialogs),
`banner` (Home message, every text approved by Jordanka first), `review` (Google Play rating sheet), `foods`
(corrections of built-in products). A file that is not valid JSON is ignored by the app (the old copy stays).
