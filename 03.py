from trie import Trie

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

t = Trie()
for w in VOCAB:
    t.insert(w)

print("=== starts_with(prefix) ===")
print("""
  Retorna True se o caminho do prefixo existe na trie.
  Não exige is_end=True — qualquer nó no caminho é suficiente.
  Isso o torna mais permissivo que search(): todo resultado True de
  search() implica True em starts_with(), mas não vice-versa.
""")

prefix_tests = [
    ("ca",     True,  "prefixo de 'can', 'cap', 'cat', 'car', 'care', 'carro', 'cart', 'careful'"),
    ("car",    True,  "prefixo que também É palavra completa"),
    ("care",   True,  "prefixo que também É palavra completa ('care', 'careful')"),
    ("b",      True,  "prefixo de 'bat', 'ball', 'band'"),
    ("do",     True,  "prefixo que é palavra E prefixo de 'dog'"),
    ("dat",    True,  "prefixo de 'data', 'date', 'dart' — não é palavra"),
    ("xyz",    False, "prefixo inexistente"),
    ("carx",   False, "caminho quebra em 'x' após 'car'"),
    ("",       True,  "prefixo vazio — sempre True (todos começam com '')"),
    ("dog",    True,  "prefixo que é palavra completa e folha"),
    ("dogs",   False, "prefixo inexistente — 'dog' é folha, sem filho 's'"),
]

print(f"{'Prefixo':<10} {'Esperado':<10} {'Obtido':<10} {'Status':<6} Observação")
print("-" * 80)
all_ok = True
for prefix, expected, obs in prefix_tests:
    got = t.starts_with(prefix)
    ok = got == expected
    all_ok = all_ok and ok
    status = "OK" if ok else "FALHOU"
    print(f"  {repr(prefix):<10} {str(expected):<10} {str(got):<10} {status:<6} {obs}")

print(f"\nTodos os testes passaram: {all_ok}")

print("\n=== Diferença entre starts_with e search ===")
examples = ["ca", "car", "care", "caret", "do", "dog", "dogs"]
print(f"{'Palavra':<10} {'search':>8} {'starts_with':>12}")
print("-" * 35)
for w in examples:
    print(f"  {w:<10} {str(t.search(w)):>8} {str(t.starts_with(w)):>12}")
