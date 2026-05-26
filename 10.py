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

print("=== Mermaid — grafo não-direcionado ===\n")
mermaid_undirected = g.to_mermaid(directed=False)
print(mermaid_undirected)

print("\n=== Mermaid — grafo direcionado (mesmas arestas) ===\n")
mermaid_directed = g.to_mermaid(directed=True)
print(mermaid_directed)

print("\n=== Validação ===")
lines_undirected = [l for l in mermaid_undirected.split("\n") if "---" in l]
lines_directed   = [l for l in mermaid_directed.split("\n") if "-->" in l]

print(f"  Linhas de aresta (undirected): {len(lines_undirected)}  (esperado: 12)")
print(f"  Linhas de aresta (directed):   {len(lines_directed)}    (esperado: 24 — cada sentido)")

assert len(lines_undirected) == 12, f"Esperado 12, obtido {len(lines_undirected)}"
print("  [OK] Sem duplicatas no modo não-direcionado")

print("""
Regra adotada para evitar duplicatas (não-direcionado):
  Ao iterar as arestas, usa-se frozenset({u, v}) como chave de controle.
  frozenset({'A','B'}) == frozenset({'B','A'}), portanto quando u='A',v='B'
  é processado, a chave é adicionada ao conjunto 'seen'. Quando v='B',u='A'
  é encontrado na iteração de B, a chave já está em 'seen' e é pulada.

  Código relevante em graph.py:
    seen = set()
    for u in sorted(self.adj):
        for v in sorted(self.adj[u]):
            key = frozenset([u, v])   # ← par não-ordenado
            if key not in seen:
                seen.add(key)
                lines.append(f"  {u} --- {v}")

Bloco Mermaid para colar em documentação (undirected):

```mermaid
""")
print(mermaid_undirected)
print("```")
