import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import PyPDF2
import pyttsx3
import threading

class PDFReaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📖 PDF to Speech Reader")
        self.root.geometry("900x600")

        self.pdf_file = None
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty("voices")

        # Force Female voice (fallback if missing)
        female_voice = None
        for v in self.voices:
            if "female" in v.name.lower():
                female_voice = v.id
                break
        self.engine.setProperty("voice", female_voice if female_voice else self.voices[1].id)

        # --- Layout (Left controls + Right preview) ---
        self.left_frame = tk.Frame(root, width=250, padx=10, pady=10, bg="#f8f9fa")
        self.left_frame.pack(side="left", fill="y")

        self.right_frame = tk.Frame(root, padx=10, pady=10, bg="#ffffff")
        self.right_frame.pack(side="right", expand=True, fill="both")

        # --- Left Panel (Controls) ---
        tk.Label(self.left_frame, text="PDF Controls", font=("Arial", 14, "bold"), bg="#f8f9fa").pack(pady=5)

        self.upload_btn = tk.Button(self.left_frame, text="📂 Upload PDF", command=self.upload_file, width=20)
        self.upload_btn.pack(pady=10)

        tk.Label(self.left_frame, text="Start Page:", bg="#f8f9fa").pack()
        self.start_page = tk.Entry(self.left_frame, width=5)
        self.start_page.insert(0, "1")
        self.start_page.pack()

        tk.Label(self.left_frame, text="End Page:", bg="#f8f9fa").pack()
        self.end_page = tk.Entry(self.left_frame, width=5)
        self.end_page.insert(0, "1")
        self.end_page.pack()

        tk.Label(self.left_frame, text="Speed (default=200):", bg="#f8f9fa").pack(pady=5)
        self.speed_entry = tk.Entry(self.left_frame, width=6)
        self.speed_entry.insert(0, "200")
        self.speed_entry.pack()

        self.read_btn = tk.Button(self.left_frame, text="▶️ Start Reading", command=self.start_reading, width=20, bg="#d4edda")
        self.read_btn.pack(pady=10)

        self.stop_btn = tk.Button(self.left_frame, text="⏹ Stop", command=self.stop_reading, width=20, bg="#f8d7da")
        self.stop_btn.pack(pady=5)

        self.save_btn = tk.Button(self.left_frame, text="💾 Save as MP3", command=self.save_as_mp3, width=20, bg="#cce5ff")
        self.save_btn.pack(pady=15)

        # --- Right Panel (PDF Preview) ---
        tk.Label(self.right_frame, text="📑 PDF Preview", font=("Arial", 14, "bold"), bg="#ffffff").pack(anchor="w")

        self.preview_text = scrolledtext.ScrolledText(self.right_frame, wrap="word", font=("Arial", 11), bg="#fdfdfd")
        self.preview_text.pack(expand=True, fill="both")

    def upload_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            self.pdf_file = file_path
            self.preview_text.delete("1.0", tk.END)

            # Show first 2 pages as preview
            with open(self.pdf_file, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                preview_text = ""
                for i in range(min(2, len(reader.pages))):
                    preview_text += f"\n--- Page {i+1} ---\n"
                    preview_text += reader.pages[i].extract_text() or "[No text detected]\n"
            self.preview_text.insert(tk.END, preview_text)
            messagebox.showinfo("File Selected", f"Loaded: {file_path.split('/')[-1]}")

    def set_speed(self):
        try:
            rate = int(self.speed_entry.get())
        except:
            rate = 200
        self.engine.setProperty("rate", rate)

    def start_reading(self):
        if not self.pdf_file:
            messagebox.showwarning("No File", "Please upload a PDF first.")
            return

        try:
            start = int(self.start_page.get()) - 1
            end = int(self.end_page.get())
        except:
            messagebox.showwarning("Invalid Input", "Enter valid start/end page numbers.")
            return

        self.set_speed()

        def read_pdf():
            with open(self.pdf_file, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                num_pages = len(reader.pages)
                end_page = min(end, num_pages)

                for page_num in range(start, end_page):
                    if not self.reading:
                        break
                    text = reader.pages[page_num].extract_text()
                    if text:
                        self.engine.say(text)
                        self.engine.runAndWait()

        self.reading = True
        threading.Thread(target=read_pdf, daemon=True).start()

    def stop_reading(self):
        self.reading = False
        self.engine.stop()

    def save_as_mp3(self):
        if not self.pdf_file:
            messagebox.showwarning("No File", "Please upload a PDF first.")
            return

        try:
            start = int(self.start_page.get()) - 1
            end = int(self.end_page.get())
        except:
            messagebox.showwarning("Invalid Input", "Enter valid start/end page numbers.")
            return

        file_out = filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("MP3 files", "*.mp3")])
        if not file_out:
            return

        self.set_speed()

        with open(self.pdf_file, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            num_pages = len(reader.pages)
            end_page = min(end, num_pages)

            text_content = ""
            for page_num in range(start, end_page):
                text_content += reader.pages[page_num].extract_text() or ""

        # Save to MP3
        self.engine.save_to_file(text_content, file_out)
        self.engine.runAndWait()
        messagebox.showinfo("Success", f"Saved audio as {file_out}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFReaderApp(root)
    root.mainloop()
