import tkinter as tk
from tkinter import filedialog, messagebox
import PyPDF2
import pyttsx3
import threading

class PDFReaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to Speech Reader")
        self.root.geometry("500x400")

        self.pdf_file = None
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty("voices")

        # --- UI Components ---
        self.upload_btn = tk.Button(root, text="📂 Upload PDF", command=self.upload_file)
        self.upload_btn.pack(pady=10)

        # Page controls
        tk.Label(root, text="Start Page:").pack()
        self.start_page = tk.Entry(root, width=5)
        self.start_page.pack()

        tk.Label(root, text="End Page:").pack()
        self.end_page = tk.Entry(root, width=5)
        self.end_page.pack()

        # Voice selection
        tk.Label(root, text="Voice:").pack(pady=5)
        self.voice_var = tk.StringVar(value="Male")
        self.voice_menu = tk.OptionMenu(root, self.voice_var, "Male", "Female")
        self.voice_menu.pack()

        # Speed control
        tk.Label(root, text="Speed (default=200):").pack(pady=5)
        self.speed_entry = tk.Entry(root, width=5)
        self.speed_entry.insert(0, "200")
        self.speed_entry.pack()

        # Buttons
        self.read_btn = tk.Button(root, text="▶️ Start Reading", command=self.start_reading)
        self.read_btn.pack(pady=10)

        self.stop_btn = tk.Button(root, text="⏹ Stop", command=self.stop_reading)
        self.stop_btn.pack()

    def upload_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            self.pdf_file = file_path
            messagebox.showinfo("File Selected", f"Loaded: {file_path.split('/')[-1]}")

    def set_voice(self):
        if self.voice_var.get() == "Male":
            self.engine.setProperty("voice", self.voices[0].id)
        else:
            self.engine.setProperty("voice", self.voices[1].id)

    def start_reading(self):
        if not self.pdf_file:
            messagebox.showwarning("No File", "Please upload a PDF first.")
            return

        try:
            start = int(self.start_page.get()) - 1  # convert to 0-index
            end = int(self.end_page.get())
        except:
            messagebox.showwarning("Invalid Input", "Enter valid start/end page numbers.")
            return

        # Speed
        try:
            rate = int(self.speed_entry.get())
        except:
            rate = 200
        self.engine.setProperty("rate", rate)

        # Voice
        self.set_voice()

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


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFReaderApp(root)
    root.mainloop()
