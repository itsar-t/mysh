## MySH – Minimal Python Shell

```
 __  __       _____ _     
|  \/  |     / ____| |    
| \  / |_   _| (___ | |__  
| |\/| | | | |\___ \| '_ \ 
| |  | | |_| |____) | | | |
|_|  |_|\__, |_____/|_| |_|
         __/ |              
        |___/               
```

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

A modern, minimal interactive shell written in Python using prompt_toolkit.

It includes autocompletion, history, autosuggest, ANSI coloring, and a modular structure designed for extensibility.

---

## Features

### Autocompletion

- `cd` shows only directories  
- `ls` shows directories and files  
- Other commands show command suggestions  

### History & Autosuggest

- Press ↑ to reuse previous commands  
- Autosuggest shows light-gray ghost text as hints  

### Colored Prompt

The prompt automatically updates to the current directory and colors each segment individually using ANSI colors.

### Colorized Help

The `help` command prints a nicely formatted list of shell commands with ANSI colors for readability.

---

## Project Structure

```
src/
    mysh/
        main.py                 → CLI entry point
        repl_prompt_toolkit.py  → The REPL (shell) logic
        shell_completer.py      → Autocompletion logic
pyproject.toml
README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/mysh.git
cd mysh
```

Create and activate a virtual environment (recommended):

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -e .
```

Run the shell:

```bash
python -m src.mysh.main
```

---

## Future Ideas

- Git branch in the prompt (like modern shells)  
- Two-line prompt (Zsh / Oh-My-Zsh style)  
- Alias support  
- Plugin system  
- Custom themes (light/dark mode)  
- Additional Unix-like commands (`cat`, `echo`, `touch`, etc.)  

If you'd like to expand the shell, the architecture is already modular and ready for feature growth.

---

## Screenshot

![Shell Screenshot](./src/docs/screenshot.png)

---

## Contributing

Pull requests are welcome.

If you would like to contribute:

1. Fork the repository  
2. Create a feature branch  
3. Commit your changes  
4. Open a Pull Request  

For larger changes, open an issue first to discuss what you would like to modify.

---

## License

MIT License

You are free to use, modify, and distribute this project under the terms of the MIT license.
