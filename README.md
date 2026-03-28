# Text Splitter ⭐

A lightweight always-on-top floating desktop tool that splits long comma-separated text (like OEM numbers) into chunks that fit within a character limit — perfect for eBay listings and similar platforms.

Built with Python and Tkinter. No installation needed beyond Python itself.

---

## Features

- ✂️ **Smart splitting** — splits by comma, never cuts a value in half
- 📋 **Auto-copy** — automatically copies the first chunk to your clipboard on split
- ⬆️ **Always-on-top** — floats above all other windows so you can use it while working in a browser
- 🔢 **Custom character limit** — default 65, but fully adjustable
- ⏭️ **Prev / Next navigation** — step through chunks one by one and auto-copy each
- 📊 **Live counter** — shows how many OEM numbers and chunks were found
- 🎨 **5 built-in themes** — Dark Blue, Midnight, Ocean, Light, Sunset

---

## Screenshots

> <img width="356" height="605" alt="image" src="https://github.com/user-attachments/assets/67a9d28c-b3ac-486d-b649-c9d376c12fbe" />
<img width="360" height="606" alt="image" src="https://github.com/user-attachments/assets/b4af8354-d7cd-4409-9b20-9425845ec0d7" />



---

## How It Works

1. Run the script
2. Paste your comma-separated text into the input box
3. The tool instantly splits it into chunks under your character limit
4. Use **Next** to step through each chunk — it auto-copies to clipboard
5. Paste each chunk wherever you need it

---

## Use Case

eBay limits certain fields to 65 characters. If you have a long list of OEM part numbers like:

```
1234567, 8901234, 5678901, 2345678, 9012345, 6789012...
```

This tool splits it into perfectly-sized chunks ready to paste one by one.

---

## Requirements

```
Python 3.8+
pyperclip
tkinter (built-in with Python)
```

Install pyperclip:

```bash
pip install pyperclip
```

---

## Run

```bash
python text_splitter.py
```

---

## Author

Built by **Areeb** — Python automation developer.  
[GitHub](https://github.com/areeb-ali91) • [Portfolio](https://areeb-ali91.github.io)
