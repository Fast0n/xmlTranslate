# xmlTranslate

[![Donate](https://img.shields.io/badge/Donate-PayPal-blue?style=flat-square)](https://paypal.me/fast0n)

Simple Python script to translate the strings of an Android `strings.xml` file into any language, checking each translation interactively.

## Install

```
pip install -r requirements.txt
```

## How to use

```
python3 main.py <input_file> <output_file> <lang_to> [--from-lang en] [-y]
```

- strings marked `translatable="false"` and empty strings are skipped
- for each string you can accept it (Enter), correct it (`n`), skip it (`s`) or quit (`q`)
- `-y` accepts every translation without asking
- the output file is saved after every string, so you can stop at any time
