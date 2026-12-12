"""Traduzione interattiva delle stringhe di un file strings.xml Android."""

import argparse
import html
import sys
import xml.etree.ElementTree as ET
from time import sleep

from translate import Translator


def parse_args():
    parser = argparse.ArgumentParser(
        description="Translate the <string> elements of an Android strings.xml file")
    parser.add_argument("input_file", help="source strings.xml")
    parser.add_argument("output_file", help="where to write the translated file")
    parser.add_argument("lang_to", help="target language code (e.g. it, en, de)")
    parser.add_argument("--from-lang", default="en",
                        help="source language code (default: en)")
    parser.add_argument("-y", "--yes", action="store_true",
                        help="accept every translation without asking")
    return parser.parse_args()


def main():
    args = parse_args()

    translator = Translator(from_lang=args.from_lang, to_lang=args.lang_to)
    tree = ET.parse(args.input_file)
    root = tree.getroot()

    strings = [item for item in root.iter('string')
               if item.get('translatable', 'true').lower() != 'false'
               and item.text and item.text.strip()]
    print(f"{len(strings)} strings to translate\n")

    try:
        for index, item in enumerate(strings, start=1):
            translation = translator.translate(item.text)
            print(f"[{index}/{len(strings)}] {item.text} -> {translation}")

            if args.yes:
                item.text = translation
            else:
                ask = input('Is this a good translation? n[no], s[skip], q[close]: ').strip().lower()
                if ask == "n":
                    item.text = html.unescape(input('Write the correct translation here: '))
                elif ask == "s":
                    pass
                elif ask == "q":
                    break
                else:
                    item.text = translation

            # Salva a ogni passo: se si interrompe non si perde il lavoro fatto
            tree.write(args.output_file, encoding="utf-8", xml_declaration=True)
            sleep(1)
            print('- - -')
    except KeyboardInterrupt:
        print("\nInterrupted, progress saved.")
        sys.exit(1)

    tree.write(args.output_file, encoding="utf-8", xml_declaration=True)
    print("Finish!")


if __name__ == "__main__":
    main()
