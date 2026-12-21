class MorseService:
    MORSE_CODE = {
        # Letters
        "A": ".-",
        "B": "-...",
        "C": "-.-.",
        "D": "-..",
        "E": ".",
        "F": "..-.",
        "G": "--.",
        "H": "....",
        "I": "..",
        "J": ".---",
        "K": "-.-",
        "L": ".-..",
        "M": "--",
        "N": "-.",
        "O": "---",
        "P": ".--.",
        "Q": "--.-",
        "R": ".-.",
        "S": "...",
        "T": "-",
        "U": "..-",
        "V": "...-",
        "W": ".--",
        "X": "-..-",
        "Y": "-.--",
        "Z": "--..",

        # Numbers
        "0": "-----",
        "1": ".----",
        "2": "..---",
        "3": "...--",
        "4": "....-",
        "5": ".....",
        "6": "-....",
        "7": "--...",
        "8": "---..",
        "9": "----.",

        # Punctuation
        ".": ".-.-.-",
        ",": "--..--",
        "?": "..--..",
        "'": ".----.",
        "!": "-.-.--",
        "/": "-..-.",
        "(": "-.--.",
        ")": "-.--.-",
        "&": ".-...",
        ":": "---...",
        ";": "-.-.-.",
        "=": "-...-",
        "+": ".-.-.",
        "-": "-....-",
        "_": "..--.-",
        '"': ".-..-.",
        "$": "...-..-",
        "@": ".--.-.",
    }

    def __init__(self, morse_code_dict: dict = MORSE_CODE):
        self.text_to_morse = morse_code_dict
        self.morse_to_text = {morse: char for char, morse in morse_code_dict.items()}

    def encode(self, text):
        """Encode a given text into Morse code.

        Args:
            text (str): The text to encode.
        Returns:
            str: The encoded text in Morse code.
        Raises:
            ValueError: If a character in the text cannot be encoded in Morse code.
        """
        encoded = ""
        words = text.split()
        for word in words:
            for char in word.upper():
                if char not in self.text_to_morse:
                    raise ValueError(f"Character '{char}' cannot be encoded in Morse code.")
                encoded += self.text_to_morse[char] + " "
            encoded += "/ "
        return encoded.strip(' /')

    def decode(self, morse_code):
        """Decode a given Morse code into text.

        Args:
            morse_code (str): The Morse code to decode.
        Returns:
            str: The decoded text.
        Raises:
            ValueError: If a Morse code sequence cannot be decoded.
        """
        decoded = ""
        words = morse_code.split("/")
        for word in words:
            for code in word.split():
                if code not in self.morse_to_text:
                    raise ValueError(f"Morse code '{code}' cannot be decoded.")
                decoded += self.morse_to_text[code]
            decoded += " "
        return decoded.strip()

