import utils.transport
import utils.session
import tkinter as tk
from gui import LexerGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = LexerGUI(root)
    root.mainloop()
