# OS Fast

Install apps on Zorin OS the way you would on Windows: no hunting for commands. OS Fast gives you two easy ways in: a simple window where you pick a folder and a file, and a right-click entry that installs a file in one click. A window at the end tells you exactly where your files went.

## What it supports

| File type | What OS Fast does |
|---|---|
| .deb | Installs the app system-wide with apt, including any missing dependencies |
| .zip | Extracts into a folder next to the file |
| .rar | Extracts into a folder next to the file, installing a helper tool the first time |
| .7z | Extracts into a folder next to the file, installing a helper tool the first time |
| .tar, .tar.gz, .tgz, .tar.xz, .tar.bz2 | Extracts into a folder next to the file |
| .gz | Unpacks into a folder named with _extracted on the end |
| .AppImage | Makes it executable so you can double-click to run it |
| .sh and .run | Asks "Run it or Cancel" first, then runs the program in a terminal |
| .rpm | Explains that RPM is for Fedora-style systems and suggests a .deb or AppImage |

Anything else shows a friendly message instead of failing.

## Install

1. Download this project as a zip (green Code button, then Download ZIP) and extract it.
2. Move the extracted folder somewhere safe, and keep it there.
3. Right-click install.sh, choose Properties, open the Permissions tab, and tick "Allow executing file as program".
4. Right-click install.sh again and choose Run as a Program.
5. When it says DONE, press any key to close the terminal.

If you move the folder later, run install.sh again from the new location.

## How to use it

**From the app window:** press the Super key, search for OS Fast, and open it. Pick the folder, pick the file, press OK, and enter your password when the terminal asks.

**From the right-click menu:**
1. Right-click a supported file.
2. Go to Scripts and click Install with OS Fast Installs.
3. A terminal opens and asks for your password if needed, so you can see everything happening.
4. When it finishes, a window shows where the files went, with Open Folder and Close buttons.

## Requirements

- Zorin OS, or another Ubuntu-based system using the Files (Nautilus) app
- zenity, for the final window (install.sh installs it for you)
- gnome-terminal, which Zorin includes

## Good to know

- Only run .sh and .run files from sources you trust. They run as programs and can change your system.
- .deb files install system-wide, so they always go to the system folders. A location choice only applies to archives and AppImages.
- Extracted archives are never deleted. Your original file stays where it was.
- On Linux Mint, the file manager is Nemo, so the scripts folder is different. Mint support is not tested yet.

## Status

Tested on Zorin OS with .deb, .zip, .rar, .7z, .tar, .tar.bz2, .gz, .AppImage and .sh files.
