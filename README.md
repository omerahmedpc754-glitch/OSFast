# OS Fast Installs

Install apps on Zorin OS the way you would on Windows: no hunting for commands. Right-click a file, choose Install, and OS Fast Installs does the rest. A window at the end tells you exactly where your files went.

## What it supports

| File type | What OS Fast Installs does |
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

## Setup (one time)

1. Download this project as a zip (green Code button, then Download ZIP) and extract it.
2. Right-click setup.sh and choose Properties.
3. Open the Permissions tab and tick "Allow executing file as program". Close the window.
4. Right-click setup.sh again and choose Run as a Program.
5. A terminal opens and may ask for your password. When it finishes, press Enter to close it.

That's it. You only do this once.

## How to use it

1. Right-click a supported file.
2. Go to Scripts and click Install with OS Fast Installs.
3. A terminal opens and asks for your password if needed, so you can see everything happening.
4. When it finishes, a window shows where the files went, with Open Folder and Close buttons.

If you don't see the Scripts menu, log out and back in once.

## Requirements

- Zorin OS, or another Ubuntu-based system using the Files (Nautilus) app
- zenity, for the final window (setup.sh installs it for you)
- gnome-terminal, which Zorin includes

## Good to know

- Only run .sh and .run files from sources you trust. They run as programs and can change your system.
- .deb files install system-wide, so they always go to the system folders. A location choice only applies to archives and AppImages.
- Extracted archives are never deleted. Your original file stays where it was.
- On Linux Mint, the file manager is Nemo, so the scripts folder is different. Mint support is not tested yet.

## Status

Tested on Zorin OS with .deb, .zip, .rar, .7z, .tar, .tar.bz2, .gz, .AppImage and .sh files.
