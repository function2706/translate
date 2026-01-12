import time

import pyperclip
from argostranslate import translate


def main():
    last = ""
    print("Clipboard translator running...")

    while True:
        try:
            text = pyperclip.paste()

            # 変化検知 & 空文字防止
            if text and text != last:
                # 翻訳
                result = translate.translate(text, "en", "ja")

                # クリップボードへ書き戻し
                pyperclip.copy(result)

                print("Translated:\n", result)
                last = result

        except Exception as e:
            print("Error:", e)

        time.sleep(0.2)  # デバウンス


if __name__ == "__main__":
    main()
