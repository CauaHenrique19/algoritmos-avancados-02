from typing import Optional

class TrieNode:

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_end: bool = False

class Trie:

    def __init__(self) -> None:
        self.root = TrieNode()

    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def _collect_words(self, node: TrieNode, prefix: str) -> list[str]:
        results: list[str] = []
        if node.is_end:
            results.append(prefix)
        for ch, child in sorted(node.children.items()):
            results.extend(self._collect_words(child, prefix + ch))
        return results

    def all_words(self) -> list[str]:
        return self._collect_words(self.root, "")

    def autocomplete(self, prefix: str, k: int) -> list[str]:
        node = self._find_node(prefix)
        if node is None:
            return []
        candidates = self._collect_words(node, prefix)
        return sorted(candidates)[:k]

    def autocorrect(self, word: str) -> Optional[str]:
        if self.search(word):
            return word

        node = self.root
        prefix = ""
        for ch in word:
            if ch not in node.children:
                break
            node = node.children[ch]
            prefix += ch

        if not prefix:
            return None

        candidates = self._collect_words(node, prefix)
        return sorted(candidates)[0] if candidates else None
