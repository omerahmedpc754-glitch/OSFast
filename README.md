# OS Fast

A simple installer for Zorin OS and other Debian-based systems, made for people switching from Windows.

Instead of guessing terminal commands, you just:
1. Select the folder with your file
2. Select the file
3. Press OK

OS Fast then installs it for you in a terminal window.

## Supported file types
- .deb (installed with dpkg, missing dependencies fixed automatically)
- .AppImage (saved and added to the app menu)
- .zip and .tar.gz / .tgz (unpacked into an OSFastApps folder)
- .sh (run as a script)

## Requirements
- Python 3 with Tkinter (sudo apt install python3-tk)
- gnome-terminal

## How to run
Keep both files in the same folder, then run:

python3 quick_installer_gui.py

## Files
- quick_installer_gui.py: the window
- install_runner.py: does the installing

## Safety
System folders like /usr and /etc are blocked as install targets.
```
