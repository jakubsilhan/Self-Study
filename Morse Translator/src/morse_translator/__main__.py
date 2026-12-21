import tkinter as tk

from morse_translator.services import MorseService
from morse_translator.ui import MainWindow

def main():
    root = tk.Tk()

    service = MorseService()

    app = MainWindow(root, service)

    root.mainloop()


if __name__ == "__main__":
    main()