from trie import Trie

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

t = Trie()
for w in VOCAB:
    t.insert(w)

print("=== Critério de desempate ===")
print("""
  Quando múltiplas palavras compartilham o mesmo prefixo máximo com a
  palavra corrigida, retorna a lexicograficamente menor entre elas.

  Justificativa: determinismo e auditabilidade.
    - A mesma entrada produz sempre a mesma saída.
    - O critério lexicográfico é independente de ordem de inserção.
    - Alternativas (frequência, comprimento) exigiriam dados extras.

  Caso sem prefixo comum (primeiro caractere fora do vocabulário):
    Retorna None. Não há base para sugerir uma correção.
""")

print("=== 6 casos de teste ===\n")

cases = [
    ("car",     "car",   "1. Palavra correta existente"),
    ("cartz",   "cart",  "2. Erro no final (prefixo 'cart' compartilhado)"),
    ("cbola",   "can",   "3. Divergência após 'c' (prefixo 'c')"),
    ("bz",      "ball",  "4. Prefixo comum curto — só 'b'"),
    ("xyz",     None,    "5. Totalmente fora do vocabulário — None"),
    ("dax",     "dart",  "6. Empate: 'dart','data','date' — retorna 'dart' (lex menor)"),
]

all_ok = True
for word, expected, desc in cases:
    got = t.autocorrect(word)
    ok = got == expected
    all_ok = all_ok and ok
    status = "OK" if ok else "FALHOU"

    prefix = ""
    node = t.root
    for ch in word:
        if ch not in node.children:
            break
        node = node.children[ch]
        prefix += ch

    candidates = t._collect_words(node, prefix) if prefix else []

    print(f"  [{status}] {desc}")
    print(f"         autocorrect({repr(word)}) = {repr(got)}  (esperado: {repr(expected)})")
    print(f"         prefixo compartilhado: {repr(prefix)}")
    print(f"         candidatos: {candidates}")
    print()

print(f"Todos os casos corretos: {all_ok}")

print("""
Complexidade: O(|word| + S)
  |word| — percorrer a trie seguindo os caracteres.
  S      — coletar palavras da subárvore do melhor prefixo.

  O sort final é O(W log W) onde W = candidatos, geralmente pequeno.
""")
