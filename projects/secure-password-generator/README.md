# 🔐 SecurePass — Python Password Generator

An offline, dark-themed Python desktop app that generates cryptographically secure passwords **10–15 characters long**.

## Features
- Length selection strictly between 10 and 15.
- Choose lowercase, uppercase, numbers and symbols; each enabled group is guaranteed.
- Uses Python `secrets` (cryptographic randomness), not `random`.
- One-click regenerate and copy to clipboard.
- No network, password storage, telemetry or third-party packages.
- Desktop GUI with standard-library Tkinter.

## Run
Install Python 3.10+ and run:
```bash
python app.py
```
On Linux, install `python3-tk` if Tkinter is unavailable.

## Test
```bash
python -m unittest discover -s tests -v
```

## API
```python
from password_generator import generate_password
print(generate_password(15))
```

## Security note
Use unique passwords and a trusted password manager with MFA. Some accounts need longer passwords than 15 characters. Passwords copied to the clipboard remain there until cleared or replaced and may be visible to local apps.
