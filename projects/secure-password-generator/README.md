# 🔐 SecurePass 2.3 — Windows Installer

SecurePass generates cryptographically random **10–15 character passwords** with a premium dark GUI. It operates entirely offline, requires no network access and stores no password history.

## Install like a normal Windows app

Download the native installer from **[SecurePass 2.3.0 GitHub Release](https://github.com/samieian/Samieian/releases/tag/securepass-v2.3.0)**.
Choose `SecurePass-Setup.exe` (not a ZIP), double-click, follow the setup wizard, and launch from the Windows Start Menu.

The installation is per-user (no administrator permission required). A desktop shortcut is optional, and the installer registers an uninstall entry in Windows Apps settings. No Python or command prompt is needed to run it.

Build workflow: [Build SecurePass Windows Installer](https://github.com/samieian/Samieian/actions/workflows/securepass-windows.yml).

The installer and app are not code-signed. Windows SmartScreen may show a publisher warning; verify the source and build before trusting the file.

## Double-click launcher (Python installed)

If Python is installed on Windows, double-click `SecurePass.pyw` in the same folder as `app.py` and `password_generator.py`. The `.pyw` launcher starts the GUI without a console. You can also create a desktop shortcut to that file.

## Building the EXE yourself (optional)

Double-click `build_windows.bat`. This automatically installs PyInstaller and creates `dist\SecurePass.exe` on your Windows computer. Building is optional if you download the Actions artifact.

## Selected design: concept 2 — Violet Glass
- Purple glass-like custom title bar with icon, drag, minimize, maximize/restore and close on Windows.
- Matching minimal purple lock icon embedded into the Windows application and installer.
- The program remains fully offline. The title bar is custom Tkinter chrome; some native Windows snapping and resizing behavior may differ from standard windows.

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
