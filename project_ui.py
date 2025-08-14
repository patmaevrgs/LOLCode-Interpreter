# Barrientos, John Paul
# Santos, Pamela Joy
# Vargas, Patricia Mae

# Import required modules 
from tkinter import filedialog
import tkinter as tk 
import tkinter.scrolledtext as st
from tkinter.filedialog import askopenfile  
import lexical_analyzer
import syntax_analyzer

# Global variables
text_area = None
contentPerLine = list()

# Function to update text area for lexemes
def updateLexemes(lexemes, lexemeClass):
    text_area1 = st.ScrolledText(win,
    width = 44,
    height = 17,
    font = ("Arial", 10))
    text_area1.place(x = 400, y = 25)
    text_area1.insert(tk.INSERT, "Lexeme\t\tClassification\n")
    for x in range(len(lexemes)):
        for y in range(len(lexemes[x])):
            text_area1.insert(tk.INSERT, "   "+ lexemes[x][y] + "\t\t" + lexemeClass[x][y] + "\n")
    syntax_analyzer.parser(lexemes, lexemeClass)
    text_area1.configure(state = 'disabled')

# Function to update text area for symbol table
def updateSymbolTable():
    text_area2 = st.ScrolledText(win,
    width = 44,
    height = 17,
    font = ("Arial", 10)) 
    text_area2.place(x = 750, y = 25)
    text_area2.insert(tk.INSERT, "   Identifier\t\t\tValue\n")
    for key, value in syntax_analyzer.variables.items():
        text_area2.insert(tk.INSERT, "   " + str(key) + "\t\t\t" + str(value) + "\n")
    text_area2.configure(state = 'disabled')

# Function to update text area for result
def updateResult():
    text_area3 = st.ScrolledText(win,
    width = 118,
    height = 17,
    font = ("Arial", 12),
    background = 'black',
    foreground = 'white')
    text_area3.place(x = 20, y = 350)
    for item in syntax_analyzer.result:
        text_area3.insert(tk.INSERT,str(item)+"\n")

# Function to update content in text areas
def update(content, action):
    global text_area
    if action == 1:
        text_area = st.ScrolledText(win,
        width = 49,
        height = 17,
        font = ("Arial", 10))
        text_area.place(x=20, y=25)
        for item in content:
            text_area.insert(tk.INSERT, str(item) + "\n")   
        # Make text area editable
        text_area.configure(state='normal')  # Remove 'state' configuration
    else:
        lexical_analyzer.main_lexer(text_area.get("1.0", "end-1c").splitlines())  # Get content directly from editable text area
        updateLexemes(lexical_analyzer.lexemes, lexical_analyzer.lexeme_class)
        updateSymbolTable()
        updateResult()

# Function to open file and read content
def open_file(action):
    global text_area  # Declare text_area as a global variable
    if action == 1:   # Button for opening a file
        content = []
        filename = filedialog.askopenfile(mode='r', filetypes=[('Lolcode files', '*.lol')])
        if filename is not None:
            code = filename.read()
            content = code.splitlines()  # Get the content per line and store in a list
        update(content, action)  # Call function to update
    else:  # Button for execute is clicked
        output = ''
        update(output, action)

# Creating tkinter window
win = tk.Tk() 
win.title("LOLCode Interpreter")
win.geometry("1100x650")
  
text_area = st.ScrolledText(win,    # Initialize text area 1
width = 49,
height = 17,
font = ("Arial", 10))
text_area.configure(state = 'normal')

text_area1 = st.ScrolledText(win,   # Initialize text area 2
width = 44,
height = 17,
font = ("Arial", 10))
text_area1.configure(state = 'disabled')

text_area2 = st.ScrolledText(win,   # Initialize text area 3
width = 44,
height = 17,
font = ("Arial", 10))
text_area2.configure(state = 'disabled')

text_area3 = st.ScrolledText(win,   # Initialize text area 4
width = 118,
height = 15,
font = ("Consolas", 12),
background = 'black',
foreground = "white")
text_area3.configure(state = 'disabled')
 
text_area.place(x = 20, y = 25)     # Place text area on the window with specified coordinates
text_area1.place(x = 400, y = 25)
text_area2.place(x = 750, y = 25)
text_area3.place(x = 20, y = 350) 
  
# Button for open folder
btn = tk.Button(win, 
text = 'Open Folder', 
width = 50,
bd = 3, 
bg = 'gray', 
fg = 'black', 
command = lambda:open_file(1)).place(x = 20, y = 0)

# Button for execute
btn1 = tk.Button(win, 
text = 'EXECUTE', 
width = 150, 
bd = 5, 
bg = 'gray', 
fg = 'black', 
command = lambda:open_file(2)).place(x = 20, y = 316)

# Label for lexemes
label = tk.Label(win, 
text = 'LEXEMES', 
width = 36, 
bd = 3, 
bg = 'gray', 
font = ("Tahoma", 12)).place(x = 400, y = 0)

# Label for symbol table
label1 = tk.Label(win, 
text = 'SYMBOL TABLE', 
width = 36, 
bd = 3, 
bg = 'gray', 
font = ("Tahoma", 12)).place(x = 750, y = 0)

win.mainloop() 