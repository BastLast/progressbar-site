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
- `fdroid`: `null` shows F-Droid as “soon”, without a link; the address of its page, `https://f-droid.org/packages/com.bastlast.progressbar/`, once it is online, makes it a link;
- `obtainium`: the link that adds the game to Obtainium, the one of the FOSS version in the README of the game;
- `appStoreId`: `null` shows the App Store as “soon”, without a link. The number of the app (between quotes) turns it into a link and adds iOS to the structured data.

Then, from the game:

- `texts/`: `short`, for search engines, is the short text of the 14 `store/*/fiche.txt` (`{n}` stands for the number of levels). The home page shows the levels rather than telling about them: keep it to a few words;
- `pages/`: the privacy and help pages, in English and French, follow its `PRIVACY.md` and `SUPPORT.md`;
- `build.py` and `drawings.py`: the phones of the home page show the place of their level in the game (`Levels.kt`), which moves when levels do.
- `static/level-*.webp`, `hardcore.webp` and `workshop-*.webp`: screens of the game on an iPhone, taken by `store/source/shoot.sh` in the game, cut to 20:9 and 1400 wide. In that of level 80, the ball is taken away: the page throws its own. To be taken again when one of these levels is redrawn.

## Google and Bing

`static/google8bf5c1f1008e2c12.html` proves to the Search Console who owns the site: keep it. `static/BingSiteAuth.xml` does the same for Bing.

## Languages

English is at the root, the others at `/fr/`, `/de/`… The root opens in the language of the browser, or in the one chosen by hand (kept in `localStorage`); any other address stays as it is. A new language is a file in `texts/` and its code in `LANGUAGES` (`build.py`).

## Credits

The font is [Inter](https://github.com/rsms/inter), under the SIL Open Font License 1.1 (`static/inter-license.txt`), cut down to the letters used here.

The throne room of Crownicles (`static/kingdom*.webp`) is by macrovector, on Freepik, as on [crownicles.com](https://crownicles.com).

The logos of the shops (`logos.py`) are those of [Simple Icons](https://simpleicons.org), under CC0.
