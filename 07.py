from graph import GraphAdjList

VERTICES = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
EDGES = [
    ("A", "B"), ("A", "C"), ("A", "D"),
    ("B", "E"), ("B", "F"),
    ("C", "G"), ("C", "H"),
    ("D", "I"),
    ("E", "J"),
    ("F", "G"),
    ("G", "I"),
    ("H", "J"),
]

g = GraphAdjList()
for v in VERTICES:
    g.add_vertex(v)
for u, v in EDGES:
    g.add_edge(u, v)

print("=== Lista de adjacência ===")
print(g)

print("\n=== Validação ===")
print(f"  Vértices: {g.vertices()}  (esperado: 10)")
all_edges = g.edges()
print(f"  Arestas (sem duplicata): {len(all_edges)}  (esperado: 12)")
print(f"  Arestas: {sorted(all_edges)}")

print("\n  Grau de cada vértice:")
for v in g.vertices():
    print(f"    {v}: grau={len(g.adj[v])}  vizinhos={sorted(g.adj[v])}")

assert g.has_edge("A", "B") and g.has_edge("B", "A"), "A-B deve ser bidirecional"
assert not g.has_edge("A", "J"), "A-J não é aresta direta"
assert not g.has_edge("A", "A"), "Sem auto-loop"
print("\n  [OK] A-B existe em ambos os sentidos")
print("  [OK] A-J não existe (não-adjacentes)")
print("  [OK] A-A não existe (sem auto-loop)")

print("""
Estrutura interna GraphAdjList:
  adj = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'E', 'F'],
    ...
  }
  Cada chave é um vértice; o valor é a lista de seus vizinhos.
  Espaço: O(V + E) — cada aresta aparece duas vezes (u em adj[v] e v em adj[u]).
""")
