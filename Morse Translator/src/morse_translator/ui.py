import tkinter as tk

from morse_translator.services import MorseService


class MainWindow:
    def __init__(self, root: tk.Tk, service: MorseService):
        self.root = root
        self.service = service
        self.updating = False

        self.root.title("Morse Code Translator")
        self.root.geometry("800x600")


        self.text_var = tk.StringVar()
        self.morse_var = tk.StringVar()

        tk.Label(root, text="Text").pack()
        tk.Entry(root, textvariable=self.text_var).pack()

        tk.Label(root, text="Morse").pack()
        tk.Entry(root, textvariable=self.morse_var).pack()

        self.text_var.trace_add("write", self.on_text_changed)
        self.morse_var.trace_add("write", self.on_morse_changed)

    def on_text_changed(self, *args):
        if self.updating:
            return

        self.updating = True
        try:
            self.morse_var.set(
                self.service.encode(self.text_var.get())
            )
        finally:
            self.updating = False

    def on_morse_changed(self, *args):
        if self.updating:
            return

        self.updating = True
        try:
            self.text_var.set(
                self.service.decode(self.morse_var.get())
            )
        finally:
            self.updating = False
