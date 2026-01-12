import time

import pyperclip

# どちらかを選ぶ
from nllb_translator import NLLBTranslator


def main():
    translator = NLLBTranslator()
    last = ""

    print("Clipboard translator running...")

    while True:
        text = pyperclip.paste()

        if text and text != last:
            result = translator.translate(text)
            print("Translated:\n", result)
            last = result

        time.sleep(0.2)


if __name__ == "__main__":
    main()
