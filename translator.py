import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

translator = Translator()

language_list = list(LANGUAGES.values())
language_codes = list(LANGUAGES.keys())

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    src_lang = source_lang.get()
    tgt_lang = target_lang.get()

    src_code = language_codes[language_list.index(src_lang)]
    tgt_code = language_codes[language_list.index(tgt_lang)]

    try:
        result = translator.translate(text, src=src_code, dest=tgt_code)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result.text)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")

def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))
    messagebox.showinfo("Copied", "Translated text copied to clipboard!")

def clear_all():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)

# Window setup
root = tk.Tk()
root.title("Language Translation Tool — CodeAlpha")
root.geometry("700x500")
root.config(bg="#f0f4f8")

# Title
tk.Label(root, text="Language Translation Tool",
         font=("Arial", 18, "bold"), bg="#f0f4f8", fg="#2d3748").pack(pady=10)

# Language selection frame
lang_frame = tk.Frame(root, bg="#f0f4f8")
lang_frame.pack(pady=5)

tk.Label(lang_frame, text="Source Language:",
         bg="#f0f4f8", font=("Arial", 11)).grid(row=0, column=0, padx=10)
source_lang = ttk.Combobox(lang_frame, values=language_list, width=20)
source_lang.set("english")
source_lang.grid(row=0, column=1, padx=10)

tk.Label(lang_frame, text="Target Language:",
         bg="#f0f4f8", font=("Arial", 11)).grid(row=0, column=2, padx=10)
target_lang = ttk.Combobox(lang_frame, values=language_list, width=20)
target_lang.set("hindi")
target_lang.grid(row=0, column=3, padx=10)

# Input Box
tk.Label(root, text="Enter Text:", bg="#f0f4f8",
         font=("Arial", 11, "bold")).pack(anchor="w", padx=30)
input_text = tk.Text(root, height=6, width=80,
                     font=("Arial", 11), relief="solid", bd=1)
input_text.pack(padx=30, pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f4f8")
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="Translate", command=translate_text,
          bg="#4CAF50", fg="white", font=("Arial", 11, "bold"),
          padx=15, pady=5).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Copy", command=copy_text,
          bg="#2196F3", fg="white", font=("Arial", 11),
          padx=15, pady=5).grid(row=0, column=1, padx=10)

tk.Button(btn_frame, text="Clear", command=clear_all,
          bg="#f44336", fg="white", font=("Arial", 11),
          padx=15, pady=5).grid(row=0, column=2, padx=10)

# Output Box
tk.Label(root, text="Translated Text:", bg="#f0f4f8",
         font=("Arial", 11, "bold")).pack(anchor="w", padx=30)
output_text = tk.Text(root, height=6, width=80,
                      font=("Arial", 11), relief="solid", bd=1)
output_text.pack(padx=30, pady=5)

root.mainloop()