
#!/bin/bash
# OS Fast Installer: One-step setup

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SOURCE="$SCRIPT_DIR/osfast-installer"

DEST_DIR="$HOME/.local/share/nautilus/scripts"
DEST="$DEST_DIR/Install with OS Fast Installer"
OLD_DEST="$DEST_DIR/Install with OS Fast Downloads"

show_error() {
    zenity --error \
        --title="OS Fast Installer Setup" \
        --text="$1" 2>/dev/null

    echo "ERROR: $1"
    read -r -p "Press Enter to close."
    exit 1
}

echo "-----------------------------------"
echo "       OS Fast Installer Setup"
echo "-----------------------------------"

# Check the main installer.
if [ ! -f "$SOURCE" ]; then
    show_error "Could not find osfast-installer next to setup.sh. Make sure both files are in the same folder."
fi

# Install Zenity if missing.
if ! command -v zenity >/dev/null 2>&1; then
    echo "Installing required component: Zenity"

    sudo apt install -y zenity || {
        show_error "Could not install Zenity."
    }
fi

# Create Nautilus Scripts directory.
mkdir -p "$DEST_DIR" || {
    show_error "Could not create the Nautilus Scripts directory."
}

# Remove previous version.
if [ -f "$OLD_DEST" ]; then
    rm -f "$OLD_DEST" || {
        show_error "Could not remove the previous menu entry."
    }
fi

# Copy the latest installer.
cp "$SOURCE" "$DEST" || {
    show_error "Could not copy OS Fast Installer."
}

# Set executable permission.
chmod +x "$DEST" || {
    show_error "Could not set executable permissions."
}

# Verify installation.
if [ ! -x "$DEST" ]; then
    show_error "Installation verification failed."
fi

# Refresh Nautilus.
nautilus -q >/dev/null 2>&1

echo ""
echo "-----------------------------------"
echo "OS Fast Installer installed!"
echo "-----------------------------------"

zenity --info \
    --title="OS Fast Installer" \
    --text="OS Fast Installer has been installed successfully!\n\nRight-click a supported file, open Scripts, and select:\n\nInstall with OS Fast Installer" \
    2>/dev/null

echo "Setup completed successfully."
read -r -p "Press Enter to close."

