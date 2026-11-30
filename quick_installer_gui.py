#!/usr/bin/env python3
import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RUNNER_PATH = os.path.join(SCRIPT_DIR, "install_runner.py")

# Set your tutorial video link or local video file path here
TUTORIAL_URL_OR_PATH = "https://www.youtube.com/watch?v=y_2H0d1ABu4"

BLOCKED_ROOT_PATHS = {
    "/",
    "/bin",
    "/boot",
    "/dev",
    "/etc",
    "/lib",
    "/lib64",
    "/opt",
    "/proc",
    "/root",
    "/run",
    "/sbin",
    "/srv",
    "/sys",
    "/usr",
    "/var",
}


def is_unsafe_root_target(path: str) -> bool:
    norm = os.path.normpath(os.path.abspath(path))
    return norm in BLOCKED_ROOT_PATHS


class OSFastInstallerGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("OS Fast — Quick Installer")
        self.root.geometry("600x375")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f5f7")

        self.folder_var = tk.StringVar()
        self.file_var = tk.StringVar()
        self.target_mode_var = tk.StringVar(value="home")
        self.custom_dest_var = tk.StringVar(value=os.path.expanduser("~"))

        self._build_header()
        self._build_picker_card()
        self._build_destination_card()
        self._build_footer()
        self.on_mode_change()

    def _build_header(self):
        header = tk.Frame(self.root, bg="#1f242d", padx=16, pady=12)
        header.pack(fill="x")

        logo_canvas = tk.Canvas(
            header, width=44, height=44, bg="#1f242d", highlightthickness=0
        )
        logo_canvas.pack(side="left", padx=(0, 12))
        logo_canvas.create_rectangle(2, 2, 42, 42, fill="#d97706", outline="#fbbf24", width=2)
        logo_canvas.create_text(
            22, 22, text="OS", fill="#ffffff", font=("Sans", 13, "bold")
        )

        title_box = tk.Frame(header, bg="#1f242d")
        title_box.pack(side="left")
        tk.Label(
            title_box,
            text="OS Fast",
            bg="#1f242d",
            fg="#ffffff",
            font=("Sans", 16, "bold"),
        ).pack(anchor="w")
        tk.Label(
            title_box,
            text="Simple folder & file installer for Zorin OS",
            bg="#1f242d",
            fg="#cbd5e1",
            font=("Sans", 9),
        ).pack(anchor="w")

        tk.Button(
            header,
            text="Watch Tutorial",
            bg="#334155",
            fg="#ffffff",
            activebackground="#475569",
            activeforeground="#ffffff",
            relief="flat",
            padx=12,
            pady=6,
            command=self.open_tutorial,
        ).pack(side="right")

    def _build_picker_card(self):
        card = tk.LabelFrame(
            self.root,
            text="1 & 2. Choose Folder and File",
            bg="#ffffff",
            fg="#111827",
            font=("Sans", 10, "bold"),
            padx=14,
            pady=10,
        )
        card.pack(fill="x", padx=16, pady=(12, 8))

        row1 = tk.Frame(card, bg="#ffffff")
        row1.pack(fill="x", pady=(0, 8))
        tk.Label(
            row1, text="Folder:", width=9, anchor="w", bg="#ffffff", fg="#1f2427"
        ).pack(side="left")
        tk.Entry(row1, textvariable=self.folder_var, relief="solid", bd=1).pack(
            side="left", fill="x", expand=True, padx=(0, 8), ipady=3
        )
        tk.Button(row1, text="Select Folder", command=self.pick_folder).pack(side="right")

        row2 = tk.Frame(card, bg="#ffffff")
        row2.pack(fill="x")
        tk.Label(
            row2, text="File:", width=9, anchor="w", bg="#ffffff", fg="#1f2427"
        ).pack(side="left")
        tk.Entry(row2, textvariable=self.file_var, relief="solid", bd=1).pack(
            side="left", fill="x", expand=True, padx=(0, 8), ipady=3
        )
        tk.Button(row2, text="Select File", command=self.pick_file).pack(side="right")

    def _build_destination_card(self):
        card = tk.LabelFrame(
            self.root,
            text="3. Install Location (Home or Other Drive — Root Excluded)",
            bg="#ffffff",
            fg="#111827",
            font=("Sans", 10, "bold"),
            padx=14,
            pady=10,
        )
        card.pack(fill="x", padx=16, pady=(0, 10))

        radio_row = tk.Frame(card, bg="#ffffff")
        radio_row.pack(fill="x", pady=(0, 6))
        tk.Radiobutton(
            radio_row,
            text="Home Folder (~)",
            variable=self.target_mode_var,
            value="home",
            bg="#ffffff",
            command=self.on_mode_change,
        ).pack(side="left", padx=(0, 20))
        tk.Radiobutton(
            radio_row,
            text="Other Drive / Folder",
            variable=self.target_mode_var,
            value="drive",
            bg="#ffffff",
            command=self.on_mode_change,
        ).pack(side="left")

        path_row = tk.Frame(card, bg="#ffffff")
        path_row.pack(fill="x")
        self.dest_entry = tk.Entry(
            path_row, textvariable=self.custom_dest_var, relief="solid", bd=1
        )
        self.dest_entry.pack(side="left", fill="x", expand=True, padx=(0, 8), ipady=3)
        self.dest_btn = tk.Button(
            path_row, text="Pick Drive/Folder", command=self.pick_install_location
        )
        self.dest_btn.pack(side="right")

    def _build_footer(self):
        footer = tk.Frame(self.root, bg="#f4f5f7", padx=16)
        footer.pack(fill="x", pady=(2, 12))

        tk.Button(footer, text="Cancel", width=10, command=self.root.quit).pack(
            side="right", padx=(8, 0)
        )
        tk.Button(
            footer,
            text="OK",
            width=12,
            bg="#d97706",
            fg="#ffffff",
            activebackground="#b45309",
            activeforeground="#ffffff",
            command=self.run_in_terminal,
        ).pack(side="right")

    def open_tutorial(self):
        target = TUTORIAL_URL_OR_PATH.strip()
        if not target:
            messagebox.showinfo(
                "Tutorial", "Set TUTORIAL_URL_OR_PATH in quick_installer_gui.py first."
            )
            return
        subprocess.Popen(
            ["xdg-open", os.path.abspath(target) if os.path.exists(target) else target]
        )

    def on_mode_change(self):
        if self.target_mode_var.get() == "home":
            self.custom_dest_var.set(os.path.expanduser("~"))
            self.dest_entry.config(state="disabled")
            self.dest_btn.config(state="disabled")
        else:
            self.dest_entry.config(state="normal")
            self.dest_btn.config(state="normal")
            if is_unsafe_root_target(self.custom_dest_var.get()):
                self.custom_dest_var.set("")

    def pick_folder(self):
        start_dir = self.folder_var.get() or os.path.expanduser("~/Downloads")
        chosen = filedialog.askdirectory(title="Select Folder", initialdir=start_dir)
        if chosen:
            self.folder_var.set(chosen)
            current_file = self.file_var.get()
            if current_file and os.path.dirname(current_file) != chosen:
                self.file_var.set("")

    def pick_file(self):
        initial_dir = self.folder_var.get()
        if not initial_dir or not os.path.isdir(initial_dir):
            initial_dir = os.path.expanduser("~/Downloads")

        chosen = filedialog.askopenfilename(
            title="Select File",
            initialdir=initial_dir,
            filetypes=[
                (
                    "Supported Files",
                    "*.zip *.tar.gz *.tgz *.AppImage *.appimage *.deb *.sh",
                ),
                ("All Files", "*.*"),
            ],
        )
        if chosen:
            self.file_var.set(chosen)
            if not self.folder_var.get():
                self.folder_var.set(os.path.dirname(chosen))

    def pick_install_location(self):
        start_dir = os.path.expanduser("~")
        for candidate in ("/media", "/mnt"):
            if os.path.isdir(candidate):
                start_dir = candidate
                break

        chosen = filedialog.askdirectory(
            title="Select Target Drive or Folder (Not Root)",
            initialdir=start_dir,
        )
        if not chosen:
            return

        if is_unsafe_root_target(chosen):
            messagebox.showwarning(
                "Root Folder Blocked",
                "Root and system directories are left untouched. Choose Home or another drive/folder.",
            )
            return

        self.custom_dest_var.set(chosen)

    def launch_terminal_command(self, cmd_list):
        # FIXED: --wait keeps gnome-terminal attached until the install finishes,
        # and we hand the terminal a clean environment and a fixed working folder.
        env = os.environ.copy()
        env.setdefault("DISPLAY", ":0")

        if shutil.which("gnome-terminal"):
            return subprocess.Popen(
                ["gnome-terminal", "--wait", "--", *cmd_list],
                cwd=SCRIPT_DIR,
                env=env,
            )
        elif shutil.which("x-terminal-emulator"):
            return subprocess.Popen(
                ["x-terminal-emulator", "-e", *cmd_list],
                cwd=SCRIPT_DIR,
                env=env,
            )
        else:
            raise RuntimeError("No supported terminal emulator found.")

    def run_in_terminal(self):
        selected_file = self.file_var.get().strip()
        if not selected_file or not os.path.isfile(selected_file):
            messagebox.showwarning("Missing File", "Please select a valid file first.")
            return

        if self.target_mode_var.get() == "home":
            install_base = os.path.expanduser("~")
        else:
            install_base = self.custom_dest_var.get().strip()

        if not install_base or not os.path.isdir(install_base):
            messagebox.showwarning(
                "Invalid Destination",
                "Please choose a valid Home folder or another drive/folder.",
            )
            return

        if is_unsafe_root_target(install_base):
            messagebox.showwarning(
                "Root Folder Blocked",
                "Root and system folders are excluded to protect system apps.",
            )
            return

        if not os.path.isfile(RUNNER_PATH):
            messagebox.showerror("Missing Script", f"Cannot find:\n{RUNNER_PATH}")
            return

        # FIXED: use the exact python that is running this app, not a bare "python3"
        python_exe = sys.executable or "/usr/bin/python3"

        shell_cmd = (
            f"{_sh_quote(python_exe)} {_sh_quote(RUNNER_PATH)} "
            f"{_sh_quote(selected_file)} {_sh_quote(install_base)}; "
            f"echo ''; read -n 1 -s -r -p 'Press any key to close this terminal...'"
        )

        try:
            self.launch_terminal_command(["bash", "-c", shell_cmd])
            # FIXED: do not destroy the window instantly. Hide it, wait a moment,
            # then quit, so the terminal is fully started before we exit.
            self.root.withdraw()
            self.root.after(1500, self.root.destroy)
        except Exception as exc:
            messagebox.showerror("Terminal Error", str(exc))


def _sh_quote(s: str) -> str:
    return "'" + s.replace("'", "'\"'\"'") + "'"


if __name__ == "__main__":
    app_root = tk.Tk()
    OSFastInstallerGUI(app_root)
    app_root.mainloop()
