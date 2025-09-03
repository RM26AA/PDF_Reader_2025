# 📖 PDF to Speech Reader

A Python desktop application that converts PDF text into speech.  
Built with **Tkinter**, **PyPDF2**, and **pyttsx3**, this app allows you to:

- 📂 Upload and preview PDF files  
- 📖 Select page ranges to read aloud  
- 🎚 Adjust reading speed  
- 🎤 Use a female voice (default)  
- ▶️ Start/Stop live reading  
- 💾 Save selected pages as an MP3 file  

---

## 🚀 Features
- **Modern GUI** with two-panel layout (controls + PDF preview)  
- **Text preview** of the first 2 pages of your PDF  
- **Threaded reading** so the UI never freezes while speaking  
- **MP3 export** for offline listening  

---

## 🛠️ Installation

Clone this repository:

```
git clone https://github.com/yourusername/pdf-to-speech-reader.git
cd pdf-to-speech-reader
```

Install the required dependencies:

```
pip install -r requirements.txt
```

## Requirements

- tkinter (comes preinstalled with Python)
- PyPDF2
- pyttsx3

## ▶️ Usage

Run the app with:

```
python pdf_reader.py
```

1. Click Upload PDF to select a file
2. Enter Start Page and End Page
3. Adjust Speed (default = 200 words/minute)
4. Click Start Reading to listen
5. Click Stop to stop reading anytime
6. Click Save as MP3 to export the speech

## 📜 License

This project is open-source and available under the MIT License.





















