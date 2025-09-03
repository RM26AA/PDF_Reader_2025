"""
# importing the modules
import PyPDF2
import pyttsx3

# path of the PDF file
path = open('Business Proposal Document1.pdf', 'rb')

# creating a PdfFileReader object
pdfReader = PyPDF2.PdfFileReader(path)

# the page with which you want to start
# this will read the page of 25th page.
from_page = pdfReader.getPage(2)

# extracting the text from the PDF
text = from_page.extractText()

# reading the text
speak = pyttsx3.init()
speak.say(text)
speak.runAndWait()
"""

import PyPDF2
import pyttsx3

# path of the PDF file
with open('Business Proposal Document1.pdf', 'rb') as path:
    # creating a PdfReader object
    pdfReader = PyPDF2.PdfReader(path)

    # selecting the 3rd page (index 2)
    from_page = pdfReader.pages[2]

    # extracting the text
    text = from_page.extract_text()

# reading the text aloud
speak = pyttsx3.init()
speak.say(text)
speak.runAndWait()
