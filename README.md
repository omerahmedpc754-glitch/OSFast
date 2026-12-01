OS Fast Downloads
Right-click a file on Zorin OS, choose Install, and OS Fast Downloads does the rest. It works like installing on Windows: no hunting for commands, and a window at the end tells you exactly where your files went.
What it supports
File type
What OS Fast Downloads does
.deb
Installs the app system-wide with apt, including any missing dependencies
.zip
Extracts into a folder next to the file
.rar
Extracts into a folder next to the file, installing a helper tool the first time
.7z
Extracts into a folder next to the file, installing a helper tool the first time
.tar, .tar.gz, .tgz, .tar.xz, .tar.bz2
Extracts into a folder next to the file
.gz
Unpacks into a folder next to the file, named with _extracted on the end
.AppImage
Makes it executable so you can double-click to run it
.sh and .run
Asks "Run it or Cancel" first, then runs the program in a terminal
.rpm
Explains that RPM is for Fedora-style systems and suggests a .deb or AppImage
Anything else shows a friendly message instead of failing.
How it works
1.  Right-click a supported file.
2.  Go to Scripts and click Install.
3.  A terminal opens and asks for your password if needed, so you can see everything happening.
4.  When it finishes, a window shows where the files went, with Open Folder and Close buttons.
Install
Download this project, open a terminal in its folder, and run this one command. It sets everything up for you:
./setup.sh
When it says Done, right-click any supported file, go to Scripts, and click Install with OS Fast Downloads.
Requirements
• Zorin OS, or another Ubuntu-based system using the Files (Nautilus) app
• zenity, for the final window (setup.sh installs it for you)
• gnome-terminal, which Zorin includes
Good to know
• Only run .sh and .run files from sources you trust. They run as programs and can change your system.
• Extracted archives are never deleted. Your original file stays where it was.
• On Linux Mint, the file manager is Nemo, so the scripts folder is different. Mint support is not tested yet.
Status
Tested on Zorin OS with .deb, .zip, .rar, .7z, .tar, .tar.bz2, .gz, .AppImage and .sh files.
