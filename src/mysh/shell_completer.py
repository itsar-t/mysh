# shell_completer.py
from prompt_toolkit.completion import Completer, Completion, WordCompleter, PathCompleter
from prompt_toolkit.document import Document

COMMANDS = ["cd", "pwd", "ls", "exit", "quit", "help"]

class ShellCompleter(Completer):
    def __init__(self):
        # Command-level completion
        self.cmds = WordCompleter(COMMANDS, ignore_case=True)

        # Path completer for cd (ONLY directories)
        self.paths_cd = PathCompleter(
            expanduser=True,
            only_directories=True
        )

        # Path completer for ls (files + directories)
        self.paths_ls = PathCompleter(
            expanduser=True,
            only_directories=False
        )

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor.lstrip()

        # ----- cd completion (directories only) -----
        if text.startswith("cd "):
            sub = text[3:]
            sub_doc = Document(sub, cursor_position=len(sub))

            for c in self.paths_cd.get_completions(sub_doc, complete_event):
                yield Completion(c.text, c.start_position, display=c.display)
            return

        # ----- ls completion (files + directories) -----
        if text.startswith("ls "):
            sub = text[3:]
            sub_doc = Document(sub, cursor_position=len(sub))

            for c in self.paths_ls.get_completions(sub_doc, complete_event):
                yield Completion(c.text, c.start_position, display=c.display)
            return

        # ----- Default: suggest commands -----
        yield from self.cmds.get_completions(document, complete_event)