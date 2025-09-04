import tkinter as tk
from tkinter import scrolledtext
import time

class BruteForceVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("🔍 Brute Force String Matching Visualizer")
        self.root.geometry("820x650")
        self.root.config(bg="#f5f5f5")

        # Header
        header = tk.Label(root, text="🔍 Brute Force String Matching Visualizer",
                          font=("Helvetica", 18, "bold"), fg="#2c3e50", bg="#f5f5f5")
        header.pack(pady=10)

        # Input Frame
        input_frame = tk.Frame(root, bg="#f5f5f5")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Enter Text:", font=("Arial", 12), bg="#f5f5f5").grid(row=0, column=0, sticky="w")
        self.text_entry = tk.Entry(input_frame, width=70, font=("Arial", 12))
        self.text_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(input_frame, text="Enter Pattern:", font=("Arial", 12), bg="#f5f5f5").grid(row=1, column=0, sticky="w")
        self.pattern_entry = tk.Entry(input_frame, width=70, font=("Arial", 12))
        self.pattern_entry.grid(row=1, column=1, padx=10, pady=5)

        # Start Button
        self.start_button = tk.Button(root, text="▶ Start Matching", command=self.start_matching,
                                      font=("Arial", 12, "bold"), bg="#3498db", fg="white",
                                      activebackground="#2980b9", width=20)
        self.start_button.pack(pady=10)

        # Output Box
        self.output_box = scrolledtext.ScrolledText(root, width=95, height=22, font=('Courier New', 10),
                                                    bg="#ecf0f1", fg="#2c3e50")
        self.output_box.pack(padx=10, pady=10)

        # Time complexity label
        self.complexity_label = tk.Label(root, text="", font=("Arial", 11, "italic"),
                                         bg="#f5f5f5", fg="#555")
        self.complexity_label.pack()

        # Status Bar
        self.status = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W,
                               bg="#dcdde1", font=("Arial", 10))
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

        # Animation state
        self.text = ""
        self.pattern = ""
        self.i = 0
        self.j = 0
        self.step = 1
        self.comparisons = 0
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
        self.status.config(text="🔄 Matching in progress...")
        self.complexity_label.config(text="")
        self.i = 0
        self.j = 0
        self.step = 1
        self.comparisons = 0
        self.running = True
        self.start_time = time.time()
        self.start_button.config(state=tk.DISABLED)
        self.animate_step()

    def animate_step(self):
        n = len(self.text)
        m = len(self.pattern)

        if self.i > n - m:
            self.output_box.insert(tk.END, "\n❌ Pattern not found in the text.\n")
            self.status.config(text="Pattern not found.")
            self.display_time_complexity()
            self.start_button.config(state=tk.NORMAL)
            return

        if self.j == 0:
            self.output_box.insert(tk.END, f"\n🔁 Step {self.step}: Comparing text[{self.i}:{self.i + m}] with pattern\n")
            self.step += 1

        self.output_box.insert(tk.END,
            f"   🔎 Comparing text[{self.i + self.j}] = '{self.text[self.i + self.j]}' with pattern[{self.j}] = '{self.pattern[self.j]}'\n")
        self.comparisons += 1

        if self.text[self.i + self.j] == self.pattern[self.j]:
            self.output_box.insert(tk.END, "      ✅ Characters match.\n")
            self.j += 1
            if self.j == m:
                self.output_box.insert(tk.END, f"\n🎉 Pattern found at index {self.i}!\n")
                self.status.config(text=f"Pattern found at index {self.i}")
                self.highlight_match(self.i, m)
                self.display_time_complexity()
                self.start_button.config(state=tk.NORMAL)
                return
            else:
                self.root.after(600, self.animate_step)  # Continue matching
        else:
            self.output_box.insert(tk.END, "      ❌ Characters do not match. Moving to next position.\n" + "-" * 70 + "\n")
            self.i += 1
            self.j = 0
            self.root.after(800, self.animate_step)

    def highlight_match(self, start, length):
        self.output_box.insert(tk.END, f"\n🔦 Highlighted in text: ")
        highlighted = (
            self.text[:start] +
            "[[" + self.text[start:start+length] + "]]" +
            self.text[start+length:]
        )
        self.output_box.insert(tk.END, highlighted + "\n")

    def display_time_complexity(self):
        elapsed_time = round(time.time() - self.start_time, 4)
        self.complexity_label.config(
            text=f"🧠 Time Complexity: O(n × m) | Comparisons: {self.comparisons} | Elapsed Time: {elapsed_time} seconds"
        )

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = BruteForceVisualizer(root)
    root.mainloop()
