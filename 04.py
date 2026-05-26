from trie import Trie

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

t = Trie()
for w in VOCAB:
    t.insert(w)

print("=== Traversal completo (a partir da raiz) ===")
all_collected = t.all_words()
print(f"Palavras coletadas ({len(all_collected)}): {all_collected}")
print(f"Vocabulário original ({len(VOCAB)}):       {sorted(VOCAB)}")

assert sorted(all_collected) == sorted(VOCAB), "Divergência!"
assert len(all_collected) == len(set(all_collected)), "Duplicata encontrada!"
print(f"\n  [OK] Nenhuma perda: coletadas={len(all_collected)} == originais={len(VOCAB)}")
print(f"  [OK] Nenhuma duplicata: set={len(set(all_collected))}")

print("\n=== Traversal a partir de prefixos específicos ===")
prefixes = ["car", "ca", "b", "da", "do", "c"]

for prefix in prefixes:
    node = t._find_node(prefix)
    if node is None:
        print(f"  Prefixo '{prefix}': não existe na trie")
        continue
    words = t._collect_words(node, prefix)
    print(f"  Prefixo '{prefix}' ({len(words)} palavras): {words}")

print("\n=== Prova de não-sobreposição entre subárvores ===")
subtrees = {
    "b":  t._collect_words(t._find_node("b"),  "b"),
    "c":  t._collect_words(t._find_node("c"),  "c"),
    "da": t._collect_words(t._find_node("da"), "da"),
    "do": t._collect_words(t._find_node("do"), "do"),
}

union = []
for prefix, words in subtrees.items():
    print(f"  Subárvore '{prefix}': {words}")
    union.extend(words)

assert sorted(union) == sorted(VOCAB)
print(f"\n  [OK] União das subárvores = vocabulário completo: {sorted(union) == sorted(VOCAB)}")
print(f"  [OK] Sem sobreposição: {len(union)} = {len(VOCAB)}")

print("""
Algoritmo _collect_words:
  1. Se node.is_end=True → acrescenta o prefix atual à lista.
  2. Para cada filho em sorted(node.children.items()):
     → recursão com prefix + ch.
  Invariante: cada caminho raiz→folha corresponde a exatamente uma palavra.
  Complexidade: O(S), S = soma dos comprimentos das palavras na subárvore.
""")
