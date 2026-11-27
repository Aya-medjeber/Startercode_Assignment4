# Packaging Guide – Movie Ticket Booking System

All commands below were run from the repository root on Windows (PowerShell).
Linux/macOS equivalents are shown where they differ.

## 1. `pyproject.toml` explained

| Section | Purpose |
|---------|---------|
| `[build-system]` | Tells pip/`build` which backend builds the package (`setuptools.build_meta`) and which tools to install in the isolated build environment (`setuptools>=77`, `wheel`). |
| `[project]` | Package metadata: `name`, `version`, `description`, `readme`, `requires-python`, `license`, `authors`, `classifiers`, runtime `dependencies` (none). |
| `[project.optional-dependencies]` | `test` extra – installs `pytest` with `pip install .[test]`. |
| `[project.scripts]` | Creates the `movie-booking` console command that calls `movie_booking.cli:main`. |
| `[tool.setuptools]` / `packages.find` | Uses the `src/` layout – only `src/movie_booking` is packaged, so tests and the driver layer are not shipped to users. |
| `[tool.pytest.ini_options]` | Puts `src` and the repo root on the path so `pytest` can run straight from the repository. |

## 2. Build the distributions

```powershell
python --version
python -m pip install --upgrade pip build
python -m build
dir dist
```

`python -m build` creates an isolated environment, installs the build
requirements and produces **both** artifacts in `dist/`:

* `movie_booking_system-1.0.0.tar.gz` – Source Distribution (sdist)
* `movie_booking_system-1.0.0-py3-none-any.whl` – Wheel (built, pure-Python, any platform)

Optional – inspect the contents:

```powershell
tar -tzf dist\movie_booking_system-1.0.0.tar.gz
python -m zipfile -l dist\movie_booking_system-1.0.0-py3-none-any.whl
```

## 3. Install into a clean virtual environment

```powershell
python -m venv clean_env
.\clean_env\Scripts\Activate.ps1        # Linux/macOS: source clean_env/bin/activate
python -m pip list                       # only pip – environment is clean
python -m pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
python -m pip show movie-booking-system
```

The source distribution installs the same way:

```powershell
python -m pip install --force-reinstall dist\movie_booking_system-1.0.0.tar.gz
```

> If PowerShell blocks `Activate.ps1`, run
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.

## 4. Run the installed application

Run from **outside** the repository folder so the installed package (not the source) is used:

```powershell
cd $env:TEMP
movie-booking --version
movie-booking
movie-booking --title "Dune" --seats 20 --name Sam --age 25 --tickets 2
python -m movie_booking
python -c "import movie_booking; print(movie_booking.__file__)"
```

The last command shows the module is loaded from `clean_env\Lib\site-packages`.

## 5. Run the tests

```powershell
deactivate
python -m pip install pytest
python -m pytest
```

## 6. Clean up

```powershell
deactivate
Remove-Item -Recurse -Force clean_env, dist, build
```
