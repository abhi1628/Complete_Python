"""Creating, indexing, slicing and searching strings. Strings are immutable."""


def main() -> None:
    s = "Python Training"
    print(len(s), s[0], s[-1], s[0:6], s[::-1], s[::2])

    # Quotes and raw strings
    print("Python's fun", 'He said "hi"', r"C:\new\table")
    multiline = """line one
line two"""
    print(multiline.splitlines())

    # Immutability: methods return new strings
    try:
        s[0] = "J"  # type: ignore[index]
    except TypeError as exc:
        print("TypeError:", exc)
    print(s.replace("Python", "Java"), "| original:", s)

    # Case
    t = "pYtHoN tRaInInG"
    print(t.lower(), t.upper(), t.title(), t.capitalize(), t.swapcase(), sep=" | ")
    print("casefold for caseless matching:", "Straße".casefold() == "STRASSE".casefold())

    # Searching
    text = "the truth is I am Iron Man"
    print(text.find("Iron"), text.find("Hulk"), text.count("a"), "Iron" in text)
    print(text.startswith("the"), text.endswith(("Man", "Woman")))

    # Splitting and joining
    words = text.split()
    print(words)
    print("-".join(words), "|", "a,b,,c".split(","), "|", "k=v=w".partition("="))

    # Stripping and padding
    print(repr("  hi  ".strip()), repr("xxhixx".strip("x")), "7".zfill(3), "hi".center(8, "-"))

    # Classification
    print("123".isdigit(), "abc".isalpha(), "abc123".isalnum(), "   ".isspace(), "Title Case".istitle())

    # Comparison is lexicographic by code point
    print("Tony" < "Steve", "apple" < "banana", "Z" < "a")

    # Concatenation: join is the efficient way to build a string in a loop
    parts = [str(i) for i in range(5)]
    print("".join(parts), "ab" * 3, "Peter Parker")


if __name__ == "__main__":
    main()
