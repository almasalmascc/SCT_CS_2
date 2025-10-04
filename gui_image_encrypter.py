import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import numpy as np
import os

# --- Define a modern color palette and fonts ---
BG_COLOR = "#2d3436"
FRAME_COLOR = "#636e72"
BUTTON_COLOR = "#0984e3"
TEXT_COLOR = "#dfe6e9"
ENTRY_BG = "#b2bec3"
FONT_BOLD = ("Arial", 12, "bold")
FONT_NORMAL = ("Arial", 10)

# --- The core encryption/decryption logic ---
def process_image_data(input_path, output_path, key):
    """Encrypts or decrypts an image using a simple XOR cipher."""
    try:
        image = Image.open(input_path)
        image_data = np.array(image, dtype=np.uint8)
        processed_data = image_data ^ key
        processed_image = Image.fromarray(processed_data)
        processed_image.save(output_path)
        return True, f"Success! Image saved to {os.path.basename(output_path)}"
    except Exception as e:
        return False, f"Error: {e}"

# --- Main Application Class ---
class ImageEncryptorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Image Encryption Tool")
        self.geometry("500x350")
        self.configure(bg=BG_COLOR)
        self.resizable(False, False)

        # Variables to store file paths
        self.input_path = tk.StringVar()
        self.output_path = tk.StringVar()

        # --- Create and layout the widgets ---
        self.create_widgets()

    def create_widgets(self):
        # --- Input File Frame ---
        input_frame = tk.Frame(self, bg=BG_COLOR, padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        input_btn = tk.Button(input_frame, text="Select Input Image", command=self.select_input, bg=BUTTON_COLOR, fg=TEXT_COLOR, font=FONT_BOLD, relief="flat")
        input_btn.pack(side="left")
        
        input_label = tk.Label(input_frame, textvariable=self.input_path, bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_NORMAL, wraplength=300)
        input_label.pack(side="left", padx=10)

        # --- Output File Frame ---
        output_frame = tk.Frame(self, bg=BG_COLOR, padx=10, pady=10)
        output_frame.pack(fill="x", padx=10, pady=5)

        output_btn = tk.Button(output_frame, text="Select Output Path", command=self.select_output, bg=BUTTON_COLOR, fg=TEXT_COLOR, font=FONT_BOLD, relief="flat")
        output_btn.pack(side="left")

        output_label = tk.Label(output_frame, textvariable=self.output_path, bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_NORMAL, wraplength=300)
        output_label.pack(side="left", padx=10)
        
        # --- Key Frame ---
        key_frame = tk.Frame(self, bg=BG_COLOR, pady=10)
        key_frame.pack(fill="x", padx=20)
        
        key_label = tk.Label(key_frame, text="Secret Key (0-255):", bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_BOLD)
        key_label.pack(side="left")

        self.key_entry = tk.Entry(key_frame, font=FONT_BOLD, width=5, bg=ENTRY_BG, relief="flat")
        self.key_entry.pack(side="left", padx=10)

        # --- Action Buttons Frame ---
        action_frame = tk.Frame(self, bg=BG_COLOR, pady=20)
        action_frame.pack(fill="x")
        
        self.encrypt_btn = tk.Button(action_frame, text="ENCRYPT", command=self.process, font=FONT_BOLD, bg="#27ae60", fg=TEXT_COLOR, relief="flat", width=15, height=2)
        self.encrypt_btn.pack(side="left", expand=True, padx=10)
        
        self.decrypt_btn = tk.Button(action_frame, text="DECRYPT", command=self.process, font=FONT_BOLD, bg="#c0392b", fg=TEXT_COLOR, relief="flat", width=15, height=2)
        self.decrypt_btn.pack(side="right", expand=True, padx=10)

    def select_input(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
        if path:
            self.input_path.set(os.path.basename(path))
            self._full_input_path = path

    def select_output(self):
        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("Bitmap", "*.bmp")])
        if path:
            self.output_path.set(os.path.basename(path))
            self._full_output_path = path

    def process(self):
        # --- Validate all inputs before processing ---
        if not hasattr(self, '_full_input_path') or not self._full_input_path:
            messagebox.showerror("Error", "Please select an input image.")
            return
            
        if not hasattr(self, '_full_output_path') or not self._full_output_path:
            messagebox.showerror("Error", "Please select an output path.")
            return

        try:
            key = int(self.key_entry.get())
            if not 0 <= key <= 255:
                raise ValueError
        except (ValueError, TypeError):
            messagebox.showerror("Error", "Key must be a whole number between 0 and 255.")
            return

        # --- Run the encryption/decryption ---
        success, message = process_image_data(self._full_input_path, self._full_output_path, key)
        
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)


if __name__ == "__main__":
    app = ImageEncryptorApp()
    app.mainloop()