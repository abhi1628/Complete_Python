# Requires: Python 3.12+
# PEP 701: f-strings are parsed by the real grammar, so they can reuse the same
# quotes, span lines, contain backslashes and comments, and nest without limit.
songs = ["Take me back to Eden", "Alkaline", "Ascensionism"]

print(f"Playlist: {", ".join(songs)}")  # same quotes inside: SyntaxError before 3.12
print(f"{"\n".join(songs)}")  # backslash inside the expression
print(
    f"{
        len(songs)  # comments are allowed in multi-line expressions
    } songs"
)
print(f"{f"{f"{f"{1 + 1}"}"}"}")  # arbitrary nesting
