# The Santa portal

The app that runs the North Pole. It's broken, and it's your job to fix it.

Part of [Twelve Bugs of Christmas](https://twelvebugs.dev): twelve small Python bugs, one every other day from 1 December.

## Set up (once)

You need Python 3.12 or newer.

```sh
cd santa-portal
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## See the portal

```sh
flask --app app run --debug
```

Open http://127.0.0.1:5000. `--debug` reloads the app whenever you save a file.

## Find out what's broken

Each department in the portal reports its bugs. What each bug is, where to look and hints are in that day's brief on [twelvebugs.dev](https://twelvebugs.dev).

```sh
pytest
```

Read the first failure carefully: which test, which file, what it expected and what it got. Then find the line that's wrong, fix it, and run `pytest` again until everything is green.

## How it's laid out

```
app.py              starts the portal
santa_portal/       the app itself (the same all month)
  dashboard.py        everything on the home screen
  deliveries.py       stops, local times and the route map
  sleigh.py, workshop.py, reindeer.py, letters.py, weather.py
  departments.py      the twelve departments and when they open
  data/               the data, as plain JSON files
  templates/          the HTML pages (widgets/ has one file per tile)
  static/             style.css and app.js
day_01/             day 1: the front desk (sign in, and Santa's greeting)
  elf.py, greeting.py the code you'll fix
  tests/              the tests that check it
  README.md           a pointer to that day's brief on twelvebugs.dev
tests/              tests for the portal itself
```

Each bug day, a new `day_NN/` folder arrives with `git pull`. The portal finds it automatically, so its pages appear without anything else changing.
