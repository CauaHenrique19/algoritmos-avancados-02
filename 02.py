from trie import Trie

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

t = Trie()
for w in VOCAB:
    t.insert(w)

print("=== Regra: prefixo vs palavra completa ===")
print("""
  search(word) retorna True se e somente se:
    1. O caminho c[0]→c[1]→...→c[n-1] existe na trie (todos os nós).
    2. O nó final satisfaz is_end=True.

  Caso 1 sem caso 2: prefixo existe, mas não é palavra (ex: 'ca').
  Caso 2 sem caso 1: impossível — is_end só é definido em nós existentes.
""")

tests = [
    ("car",     True,  "palavra existente"),
    ("cart",    True,  "palavra existente (prefixo de outra)"),
    ("careful", True,  "palavra existente (mais longa)"),
    ("ca",      False, "prefixo existente que NÃO é palavra"),
    ("car",     True,  "repetida — mesmo resultado"),
    ("carx",    False, "prefixo 'car' existe, mas 'x' não está em filhos"),
    ("cab",     False, "inexistente — 'b' não é filho de 'ca'"),
    ("",        False, "string vazia — root.is_end=False (nunca inserida)"),
    ("xyz",     False, "totalmente ausente"),
]

print(f"{'Palavra':<12} {'Esperado':<10} {'Obtido':<10} {'Status':<6} Caso")
print("-" * 70)
all_ok = True
for word, expected, desc in tests:
    got = t.search(word)
    ok = got == expected
    all_ok = all_ok and ok
    status = "OK" if ok else "FALHOU"
    print(f"  {repr(word):<12} {str(expected):<10} {str(got):<10} {status:<6} {desc}")

print(f"\nTodos os testes passaram: {all_ok}")

print("""
Decisão sobre string vazia:
  search("") verifica root.is_end. Como "" nunca é inserida explicitamente,
  root.is_end=False e search("") retorna False. Se o sistema precisar
  aceitar token vazio, basta chamar insert("") antes.
""")
