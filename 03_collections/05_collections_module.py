"""collections: Counter, defaultdict, deque, OrderedDict, ChainMap."""

from collections import ChainMap, Counter, OrderedDict, defaultdict, deque


def main() -> None:
    text = "the quick brown fox jumps over the lazy dog the end"
    counts = Counter(text.split())
    print(counts.most_common(2), counts["the"], counts["missing"])
    print(Counter("aab") + Counter("abc"))

    graph: defaultdict[str, list[str]] = defaultdict(list)
    for src, dst in [("a", "b"), ("a", "c"), ("b", "c")]:
        graph[src].append(dst)
    print(dict(graph))

    old = defaultdict(lambda: "Not an old Avenger", {1: "Tony"})
    print(old[1], "|", old[4])

    # deque: fast appends and pops at both ends
    window = deque(maxlen=3)
    for n in range(6):
        window.append(n)
    print(window)
    window.appendleft(-1)
    window.rotate(1)
    print(window)

    # OrderedDict: move_to_end makes a simple LRU structure
    lru = OrderedDict.fromkeys("abc")
    lru.move_to_end("a")
    lru.popitem(last=False)
    print(list(lru))

    # ChainMap: look up keys through several dicts in order
    defaults = {"theme": "light", "lang": "en"}
    user = {"theme": "dark"}
    settings = ChainMap(user, defaults)
    print(settings["theme"], settings["lang"])


if __name__ == "__main__":
    main()
