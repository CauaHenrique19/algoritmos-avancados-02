from graph import GraphAdjList, GraphAdjMatrix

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

gl = GraphAdjList()
gm = GraphAdjMatrix()
for v in VERTICES:
    gl.add_vertex(v)
    gm.add_vertex(v)
for u, v in EDGES:
    gl.add_edge(u, v)
    gm.add_edge(u, v)

print("""
=== VÉRTICE ===
Definição: entidade atômica do grafo, identificada por um rótulo único.

  Na lista de adjacência:
    gl.adj.keys()  →  cada chave é um vértice.

  Na matriz de adjacência:
    gm.index.keys() →  cada chave é um vértice; o valor é seu índice.

Exemplo concreto:
""")
print(f"  gl.adj.keys()   = {sorted(gl.adj.keys())}")
print(f"  gm.index        = {dict(sorted(gm.index.items()))}")
print(f"\n  O vértice 'G' existe na lista: {'G' in gl.adj}")
print(f"  O vértice 'G' existe na matriz: {'G' in gm.index}")

print("""
=== ARESTA ===
Definição: par ordenado (u, v) que denota uma relação entre dois vértices.
Em grafos não-direcionados, (u, v) e (v, u) representam a mesma aresta.

  Na lista de adjacência:
    gl.adj[u] contém v ↔ existe aresta u–v.
    gl.adj['A'] = ['B', 'C', 'D']  →  arestas A–B, A–C, A–D.

  Na matriz de adjacência:
    gm.mat[gm.index[u]][gm.index[v]] == 1 ↔ existe aresta u–v.
    gm.mat[0][1] == 1 (A=0, B=1) →  aresta A–B.

Exemplo: aresta C–G
""")
print(f"  Lista: 'G' in gl.adj['C'] = {'G' in gl.adj['C']}")
print(f"  Matriz: gm.has_edge('C','G') = {gm.has_edge('C','G')}")

print("""
=== LISTA DE ADJACÊNCIA ===
Definição: representação em que cada vértice mapeia para a coleção
de seus vizinhos diretos. Espaço O(V + E).

  Implementação: dicionário Python {vértice: [vizinhos]}.
  Acesso a vizinhos de u: gl.adj[u]  →  O(1) (acesso à lista).
  Iteração: O(grau(u)) para percorrer todos os vizinhos.
""")
print(f"  Vizinhos de 'B': {gl.adj['B']}")
print(f"  Grau de 'C': {len(gl.adj['C'])}")

print("""
=== MATRIZ DE ADJACÊNCIA ===
Definição: matriz V×V onde mat[i][j]=1 indica aresta do vértice i
para o vértice j. Espaço O(V²).

  Implementação: lista de listas + dicionário de índices.
  Consulta has_edge(u,v): O(1) — dois acessos por dicionário + um por matriz.
""")
print(f"  mat[gm.index['A']][gm.index['B']] = {gm.mat[gm.index['A']][gm.index['B']]}")
print(f"  mat[gm.index['A']][gm.index['J']] = {gm.mat[gm.index['A']][gm.index['J']]}")

print("\n=== Consulta has_edge — custo comparado ===")
queries = [("A","B"), ("C","G"), ("A","J"), ("E","F")]
print(f"  {'Aresta':<10} {'Lista':>10} {'Matriz':>10}")
print("  " + "-" * 30)
for u, v in queries:
    print(f"  ({u},{v})       {str(gl.has_edge(u,v)):>10} {str(gm.has_edge(u,v)):>10}")

print("""
Por que os custos diferem:
  Lista:  O(grau(u)) — precisa percorrer a lista de u para encontrar v.
  Matriz: O(1)       — calcula índices e acessa mat[i][j] diretamente.

  Para grafos esparsos, grau(u) << V, então a diferença é pequena.
  Para grafos densos, grau(u) → V, e a matriz ganha claramente.
""")
