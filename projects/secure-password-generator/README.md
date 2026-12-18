# 🔐 SecurePass 2.1 — Password Studio for Windows

SecurePass generates cryptographically random **10–15 character passwords** with a premium dark GUI. It operates entirely offline, requires no network access and stores no password history.

## Download and open like a normal Windows app

**No CMD is required to run the Windows executable:**

1. Open the repository's **Actions** tab and choose **Build SecurePass Windows EXE**.
2. Open the latest successful run.
3. Download the `SecurePass-Windows` build artifact and unzip it.
4. Double-click `SecurePass.exe`. No Python installation or command prompt is required.

The EXE is built on a real Windows runner using PyInstaller `--onefile --windowed`. The app is not code-signed, so Microsoft SmartScreen may show a publisher warning; verify the source and build before trusting the file.

## Double-click launcher (Python installed)

If Python is installed on Windows, double-click `SecurePass.pyw` in the same folder as `app.py` and `password_generator.py`. The `.pyw` launcher starts the GUI without a console. You can also create a desktop shortcut to that file.

## Building the EXE yourself (optional)

Double-click `build_windows.bat`. This automatically installs PyInstaller and creates `dist\SecurePass.exe` on your Windows computer. Building is optional if you download the Actions artifact.

## Features
- Cryptographic randomness: Python `secrets`.
- Four selectable character groups, all enabled groups represented.
- 10–15 character length control, strength estimate, show/hide.
- Copy button, clipboard auto-clear after 30 seconds if still unchanged and app is open.
- Keyboard shortcuts `Ctrl+G`, `Ctrl+C`.
- Entirely offline, no password history.

## Testing

`py -m unittest discover -s tests -v`

## Security notes

Password strength meter estimates entropy but is not a security guarantee. Fifteen characters is the requested maximum, not a universal best-practice maximum. Clipboard can be read by local software, and cleanup cannot be guaranteed if the application closes early.
