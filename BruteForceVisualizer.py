import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox
import time
import pygame

class BruteForceVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("🔍 Brute Force String Matching Visualizer")
        self.root.geometry("820x650")
        self.root.config(bg="#f5f5f5")

        # Initialize Pygame for sound
        pygame.mixer.init()
        self.sound_match = pygame.mixer.Sound("match.wav")     # Place match.wav in the same directory
        self.sound_mismatch = pygame.mixer.Sound("mismatch.wav") # Place mismatch.wav in the same directory

        # Header
        tk.Label(root, text="🔍 Brute Force String Matching Visualizer", font=("Helvetica", 18, "bold"),
                 fg="#2c3e50", bg="#f5f5f5").pack(pady=10)

        # Input Frame
        frame = tk.Frame(root, bg="#f5f5f5")
        frame.pack(pady=5)

        tk.Label(frame, text="Enter Text:", font=("Arial", 12), bg="#f5f5f5").grid(row=0, column=0, sticky="e")
        self.text_entry = tk.Entry(frame, width=70, font=("Arial", 12))
        self.text_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame, text="Enter Pattern:", font=("Arial", 12), bg="#f5f5f5").grid(row=1, column=0, sticky="e")
        self.pattern_entry = tk.Entry(frame, width=70, font=("Arial", 12))
        self.pattern_entry.grid(row=1, column=1, padx=10, pady=5)

        self.start_button = tk.Button(root, text="▶ Start Matching", command=self.start_matching,
                                      font=("Arial", 12, "bold"), bg="#3498db", fg="white", activebackground="#2980b9", width=20)
        self.start_button.pack(pady=10)

        # Output
        self.output_box = scrolledtext.ScrolledText(root, width=95, height=20, font=('Courier New', 10), bg="#ecf0f1", fg="#2c3e50")
        self.output_box.pack(padx=10, pady=5)

        # Time Complexity
        self.complexity_label = tk.Label(root, text="", font=("Arial", 11, "italic"), bg="#f5f5f5", fg="#555")
        self.complexity_label.pack()

        # Status bar
        self.status = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#dcdde1", font=("Arial", 10))
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

        # Algorithm state
        self.text = ""
        self.pattern = ""
        self.i = 0
        self.j = 0
        self.step = 1
        self.running = False
        self.start_time = 0

    def start_matching(self):
        self.text = self.text_entry.get()
        self.pattern = self.pattern_entry.get()

        if not self.text or not self.pattern:
            self.output_box.delete('1.0', tk.END)
            self.output_box.insert(tk.END, "⚠️ Please enter both text and pattern.\n")
            self.status.config(text="Waiting for input...")
            return

        self.output_box.delete('1.0', tk.END)
        self.status.config(text="Matching in progress...")
        self.i = 0
        self.j = 0
        self.step = 1
        self.running = True
        self.start_time = time.time()
        self.start_button.config(state=tk.DISABLED)
        self.complexity_label.config(text="")
        self.animate_step()

    def animate_step(self):
        n = len(self.text)
        m = len(self.pattern)

        if self.i > n - m:
            self.output_box.insert(tk.END, "\n❌ Pattern not found in the text.\n")
            self.status.config(text="Pattern not found.")
            self.complexity_label.config(text=f"Time Complexity: O(n*m) | Comparisons: {self.step - 1}")
            self.start_button.config(state=tk.NORMAL)
            return

        if self.j == 0:
            self.output_box.insert(tk.END, f"\n🔁 Step {self.step}: Comparing text[{self.i}:{self.i + m}] with pattern\n")
            self.step += 1

        self.output_box.insert(tk.END, f"   🔎 Comparing text[{self.i + self.j}] = '{self.text[self.i + self.j]}' with pattern[{self.j}] = '{self.pattern[self.j]}'\n")

        if self.text[self.i + self.j] == self.pattern[self.j]:
            pygame.mixer.Sound.play(self.sound_match)
            self.output_box.insert(tk.END, "      ✅ Match!\n")
            self.j += 1
            if self.j == m:
                end_time = time.time()
                self.output_box.insert(tk.END, f"\n🎉 Pattern found at index {self.i}!\n")
                self.highlight_match(self.i, m)
                self.status.config(text=f"Pattern found at index {self.i}")
                duration = round(end_time - self.start_time, 3)
                self.complexity_label.config(text=f"Time Complexity: O(n*m) | Comparisons: {self.step - 1} | Time Taken: {duration}s")
                self.blink_text()
                self.start_button.config(state=tk.NORMAL)
                return
            else:
                self.root.after(600, self.animate_step)
        else:
            pygame.mixer.Sound.play(self.sound_mismatch)
            self.output_box.insert(tk.END, "      ❌ Mismatch. Moving to next position.\n" + "-" * 70 + "\n")
            self.i += 1
            self.j = 0
            self.root.after(800, self.animate_step)

    def highlight_match(self, index, length):
        self.output_box.insert(tk.END, f"\n🔦 Highlighting matched substring in text: ")
        matched = self.text[:index] + "[[" + self.text[index:index+length] + "]]" + self.text[index+length:]
        self.output_box.insert(tk.END, matched + "\n")

    def blink_text(self, count=6):
        if count % 2 == 0:
            self.status.config(bg="#2ecc71")
        else:
            self.status.config(bg="#dcdde1")

        if count > 0:
            self.root.after(300, lambda: self.blink_text(count - 1))
        else:
            self.status.config(bg="#dcdde1")

# Initialize GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = BruteForceVisualizer(root)
    root.mainloop()
