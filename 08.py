from graph import GraphAdjMatrix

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

g = GraphAdjMatrix()
for v in VERTICES:
    g.add_vertex(v)
for u, v in EDGES:
    g.add_edge(u, v)

print("=== Matriz de adjacência ===")
print(g)

print("\n=== Validação has_edge ===")
checks = [
    ("A", "B", True),
    ("B", "A", True),
    ("A", "J", False),
    ("G", "I", True),
    ("I", "G", True),
    ("A", "A", False),
    ("Z", "A", False),
]
all_ok = True
for u, v, expected in checks:
    got = g.has_edge(u, v)
    ok = got == expected
    all_ok = all_ok and ok
    status = "OK" if ok else "FALHOU"
    print(f"  [{status}] has_edge({repr(u)}, {repr(v)}) = {got}  (esperado: {expected})")

print(f"\nTodos os checks: {all_ok}")

print("""
=== Comparação: lista vs matriz de adjacência ===

  Operação              Lista de adjacência     Matriz de adjacência
  ──────────────────────────────────────────────────────────────────
  Inserção de aresta    O(grau) verificar dup.  O(n) expansão matriz*
  Consulta adjacência   O(grau(u))              O(1) — acesso direto
  Iteração de vizinhos  O(grau(u))              O(n) — varrer linha
  Memória               O(V + E)                O(V²)

  * add_vertex é O(n) pela expansão; add_edge depois é O(1).

  Para este grafo de teste (V=10, E=12, grafo esparso):
    Lista: armazena 10 + 2×12 = 34 entradas.
    Matriz: armazena 10×10 = 100 células (76% são zeros).

  Quando a matriz vence:
    - Grafos densos (E próximo de V²): O(1) para has_edge compensa.
    - Algoritmos que precisam de has_edge frequente (ex: Floyd-Warshall).

  Quando a lista vence:
    - Grafos esparsos (E << V²): economia de memória significativa.
    - Algoritmos que iteram sobre vizinhos (BFS, DFS, Dijkstra).
""")
