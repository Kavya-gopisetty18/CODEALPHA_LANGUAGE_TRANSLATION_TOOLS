import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# --- translation logic ---
def perform_translation():
    input_text = text_entry.get("1.0", tk.END).strip()
    source_lang = src_lang_combo.get()
    target_lang = tgt_lang_combo.get()
    
    if not input_text:
        messagebox.showwarning("Input Error", "Please enter some text to translate.")
        return
        
    try:
        lang_map = {'English': 'en', 'Spanish': 'es', 'French': 'fr', 'German': 'de', 'Hindi': 'hi', 'Arabic': 'ar'}
        src_code = lang_map.get(source_lang, 'auto')
        tgt_code = lang_map.get(target_lang, 'en')
        
        translated = GoogleTranslator(source=src_code, target=tgt_code).translate(input_text)
        
        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state=tk.DISABLED)
        
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {str(e)}")

def copy_to_clipboard():
    translated_content = output_text.get("1.0", tk.END).strip()
    if translated_content:
        root.clipboard_clear()
        root.clipboard_append(translated_content)
        messagebox.showinfo("Success", "Translated text copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Nothing to copy yet.")

# --- UI Setup ---
root = tk.Tk()
root.title("CodeAlpha - Language Translation Tool")
root.geometry("550x480")
root.configure(bg="#f3f4f6")

languages = ['English', 'Spanish', 'French', 'German', 'Hindi', 'Arabic']

title_label = tk.Label(root, text="Language Translation Tool", font=("Arial", 16, "bold"), bg="#f3f4f6", fg="#1f2937")
title_label.pack(pady=15)

lang_frame = tk.Frame(root, bg="#f3f4f6")
lang_frame.pack(fill=tk.X, padx=30, pady=5)

tk.Label(lang_frame, text="From:", font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#4b5563").grid(row=0, column=0, sticky="w", padx=2)
src_lang_combo = ttk.Combobox(lang_frame, values=languages, width=15, state="readonly")
src_lang_combo.set('English')
src_lang_combo.grid(row=0, column=1, padx=10)

tk.Label(lang_frame, text="To:", font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#4b5563").grid(row=0, column=2, sticky="w", padx=10)
tgt_lang_combo = ttk.Combobox(lang_frame, values=languages, width=15, state="readonly")
tgt_lang_combo.set('Spanish')
tgt_lang_combo.grid(row=0, column=3, padx=10)

tk.Label(root, text="Enter Original Text:", font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#4b5563").pack(anchor="w", padx=30, pady=(15, 2))
text_entry = tk.Text(root, height=5, wrap=tk.WORD, font=("Arial", 11), relief=tk.SOLID, bd=1)
text_entry.pack(fill=tk.X, padx=30, pady=5)

btn_frame = tk.Frame(root, bg="#f3f4f6")
btn_frame.pack(pady=15)

translate_btn = tk.Button(btn_frame, text="Translate Text", font=("Arial", 11, "bold"), bg="#2563eb", fg="white", bd=0, padx=15, pady=5, command=perform_translation)
translate_btn.pack(side=tk.LEFT, padx=10)

copy_btn = tk.Button(btn_frame, text="Copy Result", font=("Arial", 11), bg="#10b981", fg="white", bd=0, padx=15, pady=5, command=copy_to_clipboard)
copy_btn.pack(side=tk.LEFT, padx=10)

tk.Label(root, text="Translated Output:", font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#4b5563").pack(anchor="w", padx=30, pady=(10, 2))
output_text = tk.Text(root, height=5, wrap=tk.WORD, font=("Arial", 11), bg="#e5e7eb", relief=tk.SOLID, bd=1, state=tk.DISABLED)
output_text.pack(fill=tk.X, padx=30, pady=5)

root.mainloop()