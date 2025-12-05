from functools import cache


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self, patterns):
        self.root = TrieNode()
        for pattern in patterns:
            self.insert(pattern)

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def get_prefixes(self, s):
        result = []
        node = self.root
        for i, ch in enumerate(s):
            if ch not in node.children:
                break
            node = node.children[ch]
            if node.is_end:
                result.append(s[:i + 1])
        return result


def main():
    with open(r"C:\code\AdventOfCode2024\day19\input.txt") as f:
        content = f.read()

    parts = content.strip().split("\n\n")
    if len(parts) != 2:
        print("Unexpected input format. Expected one empty line between header and patterns.")
        return

    # ✅ Fix: Strip each pattern to remove extra spaces
    available_patterns = [p.strip() for p in parts[0].strip().split(",")]
    targets = [line.strip() for line in parts[1].splitlines() if line.strip()]

    trie = Trie(available_patterns)

    @cache
    def can_assemble(s):
        if s == "":
            return True
        for prefix in trie.get_prefixes(s):
            if can_assemble(s[len(prefix):]):
                return True
        return False

    count = sum(1 for target in targets if can_assemble(target))
    print(count)


if __name__ == "__main__":
    main()
