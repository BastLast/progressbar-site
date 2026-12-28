# progressbar.bastlast.com

The site of [ProgressBar](https://github.com/BastLast/ProgressBar), a small puzzle game: one bar per level, and a different way to fill it each time. The page is a bar too.

No framework, no tracker, no cookie, nothing loaded from anywhere else. Python 3.12 is enough:

```bash
python3 build.py && python3 -m http.server -d _site
```

Every push to `main` builds the site and puts it online (`.github/workflows/site.yml`).

## When a version of the game comes out

Everything is in `site.json`:

- `levels`: the number of levels, written nowhere else;
- `appStoreId`: `null` shows the App Store as “soon”, without a link. The number of the app (between quotes) turns it into a link and adds iOS to the structured data.

Then read `texts/en.json` again: `facts` says what the game has, in each of the 14 languages (`texts/`). `pages/` holds the privacy and help pages, in English and French. For 2.0.0:

- take the texts of the 14 `store/*/fiche.txt` of the game again (achievements are optional but do send data);
- help: skipping a level now costs a token, and everyone starts over (`SUPPORT.md` of the game);
- privacy: achievements are no longer “coming”, and tokens are kept on the device (`PRIVACY.md` of the game).

## Google

`static/google8bf5c1f1008e2c12.html` proves to the Search Console who owns the site: keep it.

## Languages

English is at the root, the others at `/fr/`, `/de/`… The page offers visitors their language, it never sends them there by itself. A new language is a file in `texts/` and its code in `LANGUAGES` (`build.py`).

## Credits

The font is [Inter](https://github.com/rsms/inter), under the SIL Open Font License 1.1 (`static/inter-license.txt`), cut down to the letters used here.
