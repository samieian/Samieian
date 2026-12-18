# SecurePass 2.6 — Island Edition

A secure, offline password generator for Windows with a **rounded floating-island interface** and the approved minimalist purple-lock app icon.

## Install on Windows
Download **SecurePass-Setup.exe** from the [2.6 release](https://github.com/samieian/Samieian/releases/tag/securepass-v2.6.0) after the [Windows build](https://github.com/samieian/Samieian/actions/workflows/securepass-windows.yml) has successfully finished. Double-click the installer. No Python or CMD needed to launch the installed app.

## What's new in 2.6
- Inertial, eased mousewheel and touchpad scrolling within the main floating island.
- Smooth hover transitions on pill-shaped titlebar controls, main action buttons, password visibility toggle, navigation, and cards.
- Fresh, minimal antialiased titlebar glyphs rendered as images (no mismatched system-font icons).
- Animated password reveal with a separate immutable generated value used for clipboard copy.
- Fully rounded panels and titlebar action hit targets.
- Motion switch can disable decorative animations, including scrolling inertia.

## Previously added
- Smooth meter interpolation, animated glow on generation, animated private-session indicator and button feedback.
- Refreshed vector minimize/maximize/close icons with glowing hover hit targets.
- Optional **Motion** switch to disable decorative animations, without affecting secure generation.
- Rounded floating title bar, cards, buttons, selection tiles and navigation.
- Sharper lavender/purple color system and refreshed minimalist padlock icon.
- Password generation: **10–15 characters**, cryptographically secure `secrets`.
- Four switchable character groups, all enabled groups represented.
- Estimated entropy indicator (not an absolute guarantee of password strength).
- Show/hide and copy; automatic clipboard cleanup after 30 seconds if still unchanged and the app remains running.
- Keyboard: Ctrl+G generate, Ctrl+C copy.
- No network, accounts, telemetry or password history.

## For developers
```powershell
py -m pip install customtkinter==5.2.2
py app.py
py -m unittest discover -s tests -v
```
For packaging, the workflow uses PyInstaller and Inno Setup.

## Why might Windows SmartScreen warn?
Microsoft Defender SmartScreen can warn when software has an unknown publisher or insufficient reputation. **An icon, installer design, different filename, or disabling antivirus does not legitimately solve this.** To establish publisher identity, a trusted **Authenticode code-signing certificate** is needed, followed by signing and reputation-building. The workflow supports an optional signing certificate (GitHub repository secrets `WINDOWS_SIGN_PFX_B64` and `WINDOWS_SIGN_PFX_PASSWORD`). A signed build may still prompt SmartScreen until it gains reputation.

Do not bypass or disable SmartScreen globally. Only install software after verifying its provenance. This project is open-source, and its GitHub Actions build steps can be inspected.
