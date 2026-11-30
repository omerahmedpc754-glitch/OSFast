#!/bin/bash
# OS Fast - one-click launcher setup
# Creates the app menu entry and desktop icon for whoever runs it.

# Folder where this script (and the app files) live
APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GUI="$APP_DIR/quick_installer_gui.py"
RUNNER="$APP_DIR/install_runner.py"
ICON="$APP_DIR/OSFastimg.png"

# Check that the app files are really here
for f in "$GUI" "$RUNNER"; do
    if [ ! -f "$f" ]; then
        echo "Missing file: $f"
        echo "Keep install.sh in the same folder as the OS Fast files."
        read -n 1 -s -r -p "Press any key to close..."
        exit 1
    fi
done

# Tkinter is needed for the window. Offer to install it if missing.
if ! python3 -c "import tkinter" 2>/dev/null; then
    echo "Python Tkinter is missing. Installing it now (needs your password)..."
    sudo apt install -y python3-tk
fi

# Make the app files executable
chmod +x "$GUI" "$RUNNER"

# Build the launcher with the right paths for THIS computer
MENU_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
mkdir -p "$MENU_DIR"
LAUNCHER="$MENU_DIR/OSFast.desktop"

cat > "$LAUNCHER" <<EOF
[Desktop Entry]
Type=Application
Name=OS Fast
Comment=Simple installer for Zorin OS
Exec=/usr/bin/python3 "$GUI"
Path=$APP_DIR
Icon=$ICON
Terminal=false
Categories=Utility;
EOF

chmod +x "$LAUNCHER"

# Copy to the desktop (works with English and translated desktop folder names)
DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null)"
[ -z "$DESKTOP_DIR" ] && DESKTOP_DIR="$HOME/Desktop"

if [ -d "$DESKTOP_DIR" ]; then
    cp "$LAUNCHER" "$DESKTOP_DIR/OSFast.desktop"
    chmod +x "$DESKTOP_DIR/OSFast.desktop"
    # Mark as trusted so double click works (ignore errors on other desktops)
    gio set "$DESKTOP_DIR/OSFast.desktop" metadata::trusted true 2>/dev/null
fi

# Refresh the app menu
update-desktop-database "$MENU_DIR" 2>/dev/null

echo ""
echo "=========================================="
echo "DONE! OS Fast is ready."
echo "- Press the Super key and search for OS Fast"
echo "- Or double click the icon on your desktop"
echo "If the desktop icon looks blank, log out and back in once."
echo "=========================================="
read -n 1 -s -r -p "Press any key to close..."
