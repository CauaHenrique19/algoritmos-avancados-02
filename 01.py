from trie import Trie, TrieNode

VOCAB = ["car", "cart", "carro", "care", "careful", "bat", "ball",
         "band", "can", "cap", "cat", "data", "date", "dart", "do", "dog"]

print("=== Estrutura de TrieNode ===")
print(f"TrieNode possui: children={{}}, is_end=False por padrão")
print(f"children mapeia char → TrieNode (dicionário esparso)")
print(f"is_end=True marca exatamente o último nó de uma palavra completa\n")

t = Trie()
for w in VOCAB:
    t.insert(w)

print(f"=== Trie construída com {len(VOCAB)} palavras ===")
print(f"Vocabulário: {VOCAB}\n")

def get_node(trie, word):
    node = trie.root
    for ch in word:
        node = node.children[ch]
    return node

print("=== Nós compartilhados entre 'car', 'cart', 'carro' ===")
node_c   = trie_node = trie = t

node_car  = get_node(t, "car")
node_cart = get_node(t, "cart")
node_carro = get_node(t, "carro")

print(f"  Nó após 'car'   → is_end={node_car.is_end},  filhos={list(node_car.children.keys())}")
print(f"  Nó após 'cart'  → is_end={node_cart.is_end}, filhos={list(node_cart.children.keys())}")
print(f"  Nó após 'carro' → is_end={node_carro.is_end}, filhos={list(node_carro.children.keys())}")

print("""
Observação: 'car' e 'cart' compartilham o caminho c→a→r.
O nó 'r' tem is_end=True (pois 'car' termina aí) e também possui
o filho 't' (caminho de 'cart'). is_end não bloqueia filhos.
""")

print("=== Testes mínimos de inserção ===\n")

t2 = Trie()
t2.insert("python")
node = get_node(t2, "python")
assert node.is_end is True, "Falhou: palavra nova não marcada como is_end"
assert "python" in t2.all_words()
print("  [OK] Inserção de palavra nova: 'python' → is_end=True, presente em all_words()")

t2.insert("python")
t2.insert("python")
count = t2.all_words().count("python")
assert count == 1, f"Falhou: palavra duplicada aparece {count} vez(es)"
print(f"  [OK] Inserção repetida: 'python' inserida 3× → aparece {count} vez em all_words()")

t3 = Trie()
t3.insert("car")
t3.insert("cart")
node_car_  = get_node(t3, "car")
node_cart_ = get_node(t3, "cart")
assert node_car_.is_end is True
assert node_cart_.is_end is True
assert "t" in node_car_.children  # 'cart' é filho de 'car'
print("  [OK] Prefixo de outra: 'car' e 'cart' → ambos is_end=True, 'car' tem filho 't'")
