from trie import Trie
from graph import GraphAdjList

SERVICES = [
    "auth", "api-gateway", "user", "billing", "payment",
    "notification", "email", "cache", "database", "logging",
]

EDGES = [
    ("auth",         "api-gateway"),
    ("auth",         "user"),
    ("api-gateway",  "billing"),
    ("api-gateway",  "payment"),
    ("api-gateway",  "notification"),
    ("billing",      "payment"),
    ("notification", "email"),
    ("cache",        "database"),
    ("logging",      "auth"),
    ("logging",      "api-gateway"),
    ("user",         "cache"),
    ("payment",      "cache"),
]

trie = Trie()
for name in SERVICES:
    trie.insert(name)

graph = GraphAdjList()
for v in SERVICES:
    graph.add_vertex(v)
for u, v in EDGES:
    graph.add_edge(u, v)

print("=== Estruturas construídas ===")
print(f"  Vértices no grafo ({len(graph.adj)}): {sorted(graph.adj.keys())}")
print(f"  Palavras na trie  ({len(trie.all_words())}): {trie.all_words()}")
assert sorted(graph.adj.keys()) == sorted(trie.all_words()), "Índice dessincronizado!"
print("  [OK] Trie e grafo em sincronismo\n")

def find_vertices_by_prefix(prefix: str, k: int) -> list[str]:
    candidates = trie.autocomplete(prefix, k)
    return [c for c in candidates if c in graph.adj]

print("=== Consultas por prefixo ===\n")

queries = [
    ("a",   5, "tudo que começa com 'a'"),
    ("not", 5, "serviços de notificação"),
    ("ca",  5, "serviços 'cache' e derivados"),
    ("pay", 3, "pagamentos"),
    ("x",   5, "prefixo inexistente"),
]

for prefix, k, desc in queries:
    result = find_vertices_by_prefix(prefix, k)
    print(f"  find_vertices_by_prefix('{prefix}', k={k})  [{desc}]")
    print(f"    → {result}")
    if result:
        for v in result:
            print(f"       vizinhos de '{v}': {sorted(graph.adj[v])}")
    print()

print("=== Verificação: todos os vértices são encontráveis ===")
for v in SERVICES:
    prefix = v[:2]
    found = find_vertices_by_prefix(prefix, k=100)
    assert v in found or not trie.starts_with(prefix), f"'{v}' não encontrado com prefixo '{prefix}'"
print("  [OK] Todos os vértices são localizáveis por seus 2 primeiros caracteres")
