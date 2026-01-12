import time

import pyperclip
from argostranslate import translate

from nllb_translator import NLLBTranslator

mode = "nllb"


def main():
    translator = NLLBTranslator() if mode == "nllb" else None
    last = ""

    print("Clipboard translator running...")

    while True:
        text = pyperclip.paste()

        if text and text != last:
            if not translator:
                result = translate.translate(text, "en", "ja")
            else:
                result = translator.translate(text)

            print("Translated:\n", result)
            last = text

        time.sleep(0.2)


if __name__ == "__main__":
    main()
