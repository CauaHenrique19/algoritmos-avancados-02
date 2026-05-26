from trie import Trie

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

t = Trie()
for w in VOCAB:
    t.insert(w)

print("=== Prefixo 'c' — mais de k palavras ===")
all_c = t.autocomplete("c", k=100)
print(f"  Todas com 'c' ({len(all_c)}): {all_c}")
for k in [3, 5, 8]:
    result = t.autocomplete("c", k=k)
    print(f"  autocomplete('c', k={k}): {result}")

print("\n=== Prefixo 'do' — menos de k palavras ===")
all_do = t.autocomplete("do", k=100)
print(f"  Todas com 'do': {all_do}")
result = t.autocomplete("do", k=10)
print(f"  autocomplete('do', k=10): {result}  (retorna só {len(all_do)} mesmo pedindo 10)")

print("\n=== Prefixo inexistente ===")
for prefix in ["xyz", "z", "carx"]:
    result = t.autocomplete(prefix, k=5)
    print(f"  autocomplete('{prefix}', k=5): {result}")

print("\n=== Verificação de ordenação lexicográfica ===")
result = t.autocomplete("ca", k=10)
print(f"  autocomplete('ca', k=10): {result}")
assert result == sorted(result), "Resultado não está ordenado!"
print(f"  [OK] resultado == sorted(resultado)")

print("\n=== Prefixo que é palavra completa ('car') ===")
result = t.autocomplete("car", k=5)
print(f"  autocomplete('car', k=5): {result}")
assert "car" in result, "'car' deve estar no resultado"
print(f"  [OK] 'car' incluída no próprio autocomplete")

print("""
Análise de complexidade — autocomplete(prefix, k):

  Variáveis:
    p = |prefix|        — comprimento do prefixo
    S = soma dos |w| para toda palavra w na subárvore do prefixo
    W = número de palavras na subárvore

  Etapa 1 — _find_node(prefix):  O(p)
  Etapa 2 — _collect_words:      O(S)   (cada caractere visitado uma vez)
  Etapa 3 — sorted(candidates):  O(W log W)
  Etapa 4 — fatiamento [:k]:     O(k)

  Total: O(p + S + W log W)

  Na prática, S domina quando a subárvore é grande.
  Para vocabulários com comprimento médio L: S ≈ W · L.
  Portanto: O(p + W · L + W log W) = O(p + W(L + log W)).

  Caso típico k << W: ainda precisamos coletar e ordenar tudo (W palavras)
  para garantir o menor k lexicograficamente. Otimização possível: usar
  heap de tamanho k durante a coleta → O(p + S + W log k).
""")
