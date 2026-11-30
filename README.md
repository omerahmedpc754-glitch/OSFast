# OS Fast

A simple installer for Zorin OS and other Debian-based systems, made for people switching from Windows. Pick a folder, pick a file, press OK, and OS Fast installs it for you in a terminal. No commands to guess.

## Supported file types
- .deb (installed with dpkg, missing dependencies fixed automatically)
- .AppImage (saved and added to your app menu)
- .zip and .tar.gz / .tgz (unpacked into an OSFastApps folder)
- .sh (run as a script)

## Requirements
- Python 3 with Tkinter (install.sh installs it for you if missing)
- gnome-terminal

## Install OS Fast

1. Download this repo as a zip (green Code button, then Download ZIP).
2. Extract the zip.
3. Move the extracted folder somewhere safe, and keep it there. Don't move it after step 6.
4. Right click install.sh, choose Properties, open the Permissions tab, and tick "Allow executing file as program". Click OK.
5. Right click install.sh again and choose Run as a Program.
6. A terminal opens and may ask for your password. When it says DONE, press any key (or Enter) to close it.

## Open OS Fast

Press the Super (Windows) key and search for OS Fast. Click the icon to open it. You may also see an icon on your Desktop, and you can use either one.

## Using OS Fast

1. Install location: this is set to your Home folder by default. If you want to install to another drive or folder, choose "Other Drive / Folder", click "Pick Drive/Folder" and choose it. Root and system folders are blocked on purpose to protect your system.
2. Click Select Folder and choose the exact folder where your file is.
3. Click Select File and pick the file you want to install from that folder.
4. Click OK. A terminal opens and asks for your password. Type it (nothing shows while you type, that's normal) and wait for it to finish.

## Hiding the OS Fast folder

If you want to hide the folder, do not rename it with a dot at the start. That breaks the launcher. Instead, ask an AI assistant such as Gemini or ChatGPT for a command to hide a folder without renaming it, and give it the app name (OS Fast) and the folder's location.

## Moved the folder?

Run install.sh again from the new location.
