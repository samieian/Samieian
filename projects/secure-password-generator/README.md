# 🔐 SecurePass 2.0 — Password Studio

A premium dark desktop password generator, built in pure Python and **100% offline**.

## New in 2.0
- Redesigned 920×660 app: sidebar, security status, two dark control panels, blue/cyan accents.
- Interactive password length slider (strictly **10–15 characters**).
- Four selectable character groups, with at least one of every selected group guaranteed.
- Approximate entropy/strength meter (a theoretical estimate, not a security guarantee).
- Show/hide password, regenerate, and copy buttons.
- Clipboard automatically clears after 30 seconds **if the app is still running and the clipboard is unchanged**.
- Keyboard shortcuts: `Ctrl+G` generate and `Ctrl+C` copy.
- Secure local randomness via `secrets`; no remote calls or saved password history.

## Requirements
Python 3.10+ with Tkinter. No pip dependencies.

## Run (Windows CMD or PowerShell, not the Python `>>>` prompt)
```powershell
py app.py
```

On Linux, install `python3-tk` if missing.

## Tests
```powershell
py -m unittest discover -s tests -v
```

## Security notes
Use a unique password for each account and MFA. The 10–15 character limit is per this app's design; longer passwords can be preferable. The meter is an approximation based on character set size and length. Clipboard contents may be read by other local software, and cannot be guaranteed to clear if the app closes before the timer.
