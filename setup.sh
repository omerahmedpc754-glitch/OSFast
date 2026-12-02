#!/bin/bash
# OS Fast Downloads: one-step setup
# Puts the installer in the Files right-click menu, so nothing is typed by hand.

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SOURCE="$SCRIPT_DIR/osfast-downloads-installer"
DEST_DIR="$HOME/.local/share/nautilus/scripts"
DEST="$DEST_DIR/Install with OS Fast Downloads"

if [ ! -f "$SOURCE" ]; then
  echo "Could not find osfast-downloads-installer next to setup.sh."
  echo "Make sure both files are in the same folder."
  read -r -p "Press Enter to close."
  exit 1
fi

echo "OS Fast Downloads: setting up..."

# The final window needs zenity.
if ! command -v zenity >/dev/null 2>&1; then
  echo "Installing zenity (asks for your password once)..."
  sudo apt install -y zenity
fi

mkdir -p "$DEST_DIR"
cp "$SOURCE" "$DEST"
chmod +x "$DEST"

# Restart Files so the new menu entry shows up.
nautilus -q >/dev/null 2>&1

echo ""
echo "Done! Right-click any supported file, go to Scripts,"
echo "and click 'Install with OS Fast Downloads'."
read -r -p "Press Enter to close."
