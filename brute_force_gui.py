import tkinter as tk
from tkinter import scrolledtext

def brute_force_match(text, pattern, output_box):
    output_box.delete('1.0', tk.END)
    n = len(text)
    m = len(pattern)
    found = False
    step = 1

    for i in range(n - m + 1):
        output_box.insert(tk.END, f"Step {step}: Comparing text[{i}:{i+m}] with pattern\n")
        step += 1
        match = True
        for j in range(m):
            output_box.insert(tk.END, f"  Comparing text[{i+j}] = '{text[i+j]}' with pattern[{j}] = '{pattern[j]}'\n")
            if text[i + j] != pattern[j]:
                output_box.insert(tk.END, "    ❌ Characters do not match. Moving to next position.\n\n")
                match = False
                break
            else:
                output_box.insert(tk.END, "    ✅ Characters match.\n")
        if match:
            output_box.insert(tk.END, f"\n🎉 Pattern found at index {i}!\n")
            found = True
            break
        output_box.insert(tk.END, "-"*50 + "\n")
    
    if not found:
        output_box.insert(tk.END, "\n❌ Pattern not found in the text.\n")

def start_matching():
    text = text_entry.get()
    pattern = pattern_entry.get()
    if not text or not pattern:
        output_box.delete('1.0', tk.END)
        output_box.insert(tk.END, "Please enter both text and pattern.")
        return
    brute_force_match(text, pattern, output_box)

# GUI Setup
root = tk.Tk()
root.title("Brute Force String Matching")
root.geometry("700x500")

tk.Label(root, text="Enter Text:", font=('Arial', 12)).pack()
text_entry = tk.Entry(root, width=80)
text_entry.pack(pady=5)

tk.Label(root, text="Enter Pattern:", font=('Arial', 12)).pack()
pattern_entry = tk.Entry(root, width=80)
pattern_entry.pack(pady=5)

tk.Button(root, text="Start Matching", command=start_matching, font=('Arial', 12), bg="lightblue").pack(pady=10)

output_box = scrolledtext.ScrolledText(root, width=85, height=20, font=('Courier', 10))
output_box.pack(pady=10)

root.mainloop()
