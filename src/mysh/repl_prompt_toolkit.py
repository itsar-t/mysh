import os
from pathlib import Path

from mysh.shell_completer import  ShellCompleter

from prompt_toolkit import PromptSession
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.completion import PathCompleter
from pathlib import Path
from prompt_toolkit.formatted_text import HTML
from prompt_toolkit.shortcuts import print_formatted_text

def show_help():
    return HTML(
        "<skyblue>Available commands:</skyblue>\n"
        "  <ansigreen>cd</ansigreen>   <white>- change directory</white>\n"
        "  <ansigreen>ls</ansigreen>   <white>- list files</white>\n"
        "  <ansigreen>pwd</ansigreen>  <white>- show current directory</white>\n"
        "  <ansigreen>help</ansigreen> <white>- show this help menu</white>\n"
        "  <ansigreen>exit</ansigreen> <white>- quit the shell</white>\n"
    )


COLORS = [
    "ansired", "ansigreen", "ansiyellow", 
     "ansimagenta", "ansicyan"
]

def colored_path_prompt():
    cwd = str(Path.cwd())
    parts = cwd.split("\\")
    result = ""

    for i, part in enumerate(parts):
        color = COLORS[i % len(COLORS)]
        # färga varje del
        result += f"<{color}>{part}</{color}>"

        # lägg till vit backslash mellan delarna
        if i < len(parts) - 1:
            result += "<white>\\</white>"

    # lägg till promptsymbolen
    result += "<ansiyellow>></ansiyellow> "

    return HTML(result)

def show_help():
    return HTML(
        "<skyblue>Available commands:</skyblue>\n"
        "  <ansigreen>cd</ansigreen>   <white>- change directory</white>\n"
        "  <ansigreen>ls</ansigreen>   <white>- list files</white>\n"
        "  <ansigreen>pwd</ansigreen>  <white>- show current directory</white>\n"
        "  <ansigreen>help</ansigreen> <white>- show this help menu</white>\n"
        "  <ansigreen>exit</ansigreen> <white>- quit the shell</white>\n"
    )


def run():
    session = PromptSession(
        lambda: colored_path_prompt(),
        history=InMemoryHistory(),
        auto_suggest=AutoSuggestFromHistory(),
        completer=ShellCompleter(), #Default complements commands
    )


    while True:
        try:
            line = session.prompt()
        except (EOFError, KeyboardInterrupt):
            print("Bye!")
            break

        if not line.strip():
            continue

        parts = line.split(maxsplit=1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        if cmd in ("exit", "quit"):
            print("Bye!")
            break
        elif cmd == "pwd":
            print(Path.cwd())
        elif cmd == "ls":
            target = Path(arg.strip('"')) if arg else Path.cwd()
            try:
                for p in sorted(target.iterdir()):
                    print(("📁" if p.is_dir() else "📄"), p.name)
            except Exception as e:
                print(f"Error: {e}")
        elif cmd == "cd":
            
            # If the user presses Tab after typing "cd ", we want to switch the completer to file paths.
            # A simple way to do this is to ask for the path in a second prompt with path completion.
            # (Alternatively, you can switch completers dynamically — see the next example.)

            dest = arg
            if not dest:
                dest = PromptSession(
                    "cd ",
                    completer=PathCompleter(expanduser=True, only_directories=True),
                    auto_suggest=AutoSuggestFromHistory(),
                ).prompt()
            try:
                os.chdir(Path(dest.strip('"')).expanduser())
            except Exception as e:
                print(f"Error: {e}")
        elif cmd == "help":
            print_formatted_text(show_help())

        else:
            print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    run()