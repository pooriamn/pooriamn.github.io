# pooriamn.github.io

Source of my site, [pooriamn.github.io](https://pooriamn.github.io/). Plain HTML, CSS and a little JavaScript, served by GitHub Pages. No framework, no cookies, no tracking, fonts included.

- `python build.py` writes the pages. It needs only the standard library.
- `python data/export.py <path to electrochem-toolkit>` takes the figures from the public studies, so that no number is typed by hand.
- `data/publications.json` holds the papers.

The figures work in the browser. The line on the Tafel page is a least-squares fit to the simulated sweep, for whatever window you choose. All three studies use simulated data and say so.

Fira Sans is under the SIL Open Font License, see `assets/fonts`.
