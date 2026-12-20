class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    print(list(Unique([1, 1, 2, 2, 3])))
    print(list(Unique(x % 3 for x in range(10))))
    letters = ["a", "A", "b", "B", "a", "B"]
    print(list(Unique(letters)))
    print(list(Unique(letters, ignore_case=True)))
