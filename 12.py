print("""
╔══════════════════════════════════════════════════════════════════╗
║          DECISÕES DE PROJETO E COMPLEXIDADE — TP02              ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. COMPLEXIDADE DAS OPERAÇÕES DA TRIE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Variáveis:
    L  = comprimento da palavra / prefixo.
    W  = número de palavras na subárvore do prefixo.
    S  = soma dos comprimentos das palavras na subárvore.
    k  = número de sugestões pedidas (autocomplete).

  ┌──────────────────┬───────────────┬────────────────────────────┐
  │ Operação         │ Complexidade  │ Justificativa               │
  ├──────────────────┼───────────────┼────────────────────────────┤
  │ insert(word)     │ O(L)          │ Um nó criado/visitado p/ ch │
  │ search(word)     │ O(L)          │ _find_node + checar is_end  │
  │ starts_with(p)   │ O(L)          │ _find_node apenas           │
  │ _collect_words   │ O(S)          │ Cada char visitado 1 vez    │
  │ autocomplete(p,k)│ O(L+S+W log W)│ find + collect + sort       │
  │ autocorrect(w)   │ O(L+S)        │ Seguir path + coletar       │
  │ all_words()      │ O(S_total)    │ Collect da raiz             │
  └──────────────────┴───────────────┴────────────────────────────┘

  Espaço: O(A·L_max·N) onde A=tamanho do alfabeto, N=palavras inseridas.
  Na prática, muito menor porque os filhos são esparsos (dicionário).

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. COMPARAÇÃO: LISTA vs MATRIZ DE ADJACÊNCIA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ┌─────────────────────┬──────────────────────┬───────────────────────┐
  │ Operação            │ Lista de adjacência   │ Matriz de adjacência  │
  ├─────────────────────┼──────────────────────┼───────────────────────┤
  │ add_vertex          │ O(1)                  │ O(V) — expansão mat.  │
  │ add_edge            │ O(grau) dup. check    │ O(1) após add_vertex  │
  │ has_edge(u, v)      │ O(grau(u))            │ O(1)                  │
  │ Vizinhos de u       │ O(grau(u))            │ O(V) — varrer linha   │
  │ Memória             │ O(V + E)              │ O(V²)                 │
  │ Grafo esparso (E≪V²)│ Eficiente             │ Desperdiça V²-E zeros │
  │ Grafo denso (E≈V²)  │ Overhead de listas    │ Acesso O(1) vantajoso │
  └─────────────────────┴──────────────────────┴───────────────────────┘

  Exemplo numérico — grafo deste TP (V=10, E=12):
    Lista:  10 + 2×12 = 34 entradas.
    Matriz: 10×10 = 100 células; 76 são zeros (76% de desperdício).

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. QUAL REPRESENTAÇÃO ESCOLHER?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Grafo ESPARSO com milhões de vértices (ex: rede social, web):
    → Lista de adjacência.
    Razão: O(V + E) vs O(V²). Para V=10^6 e E=10^7 (grau médio 10):
      Lista:  ~10^7 entradas.
      Matriz: 10^12 células (inviável em memória — requer ~8 TB para int64).
    Algoritmos típicos (BFS, DFS, Dijkstra) iteram sobre vizinhos,
    operação O(grau) em ambos, mas a lista não desperdiça espaço.

  Grafo DENSO com poucos vértices (ex: grafo de fluxo, tabuleiro):
    → Matriz de adjacência.
    Razão: has_edge O(1) vs O(grau) quando grau ≈ V.
    Floyd-Warshall, algoritmos de caminho mínimo all-pairs se beneficiam
    do acesso O(1). Com V pequeno, V² é manejável.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. DECISÕES TÉCNICAS JUSTIFICADAS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DECISÃO 1 — Trie: dicionário esparso como children (não array fixo)
─────────────────────────────────────────────────────────────────────
  Alternativa considerada: array de tamanho 26 (alfabeto inglês) ou
  128 (ASCII) por nó.

  Escolha: dict Python (dicionário hash).

  Justificativa:
    a) Espaço: com dicionário, nós com poucos filhos ocupam O(filhos reais)
       em vez de O(26). Para vocábulário inglês com comprimento médio 7
       e branching factor médio ~3, a economia é 26/3 ≈ 8× por nó.
    b) Generalidade: suporta qualquer alfabeto (unicode, IDs com hífen)
       sem alterar a estrutura — usado em 11.py com nomes de serviços.
    c) Custo: acesso por chave O(1) amortizado vs O(1) direto por índice.
       A diferença prática é negligenciável para inserção/busca com L≤100.

  Quando array fixo seria melhor:
    Acesso com índice inteiro é ligeiramente mais rápido por cache locality.
    Para aplicações críticas de latência (mecanismos de busca com bilhões
    de queries/dia), o array de 26 pode ser preferível com alfabeto limitado.

DECISÃO 2 — Grafo: list (não set) para vizinhos na lista de adjacência
─────────────────────────────────────────────────────────────────────────
  Alternativa considerada: set para vizinhos → has_edge O(1), sem duplicata.

  Escolha: list com verificação explícita de duplicata em add_edge.

  Justificativa:
    a) Ordem determinística: list preserva ordem de inserção, tornando
       to_mermaid() e __str__() reprodutíveis. Com set, a ordem seria
       aleatória entre execuções (variação de hash).
    b) Iteração previsível: algoritmos que iteram sobre vizinhos (BFS/DFS)
       produzem o mesmo caminho dado a mesma entrada — essencial para
       depuração e testes.
    c) Custo da verificação: add_edge faz 'v in adj[u]', que é O(grau).
       Para grafos esparsos com grau médio baixo, isso é O(1) prático.

  Quando set seria melhor:
    Se add_edge for chamado milhões de vezes com grafos de grau alto,
    a verificação O(grau) se torna gargalo. Trocar list por set elimina
    a duplicata automaticamente em O(1), mas perde a ordem determinística.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. ORGANIZAÇÃO OO — POR QUE NÃO É APENAS ESTILO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Trie:
    TrieNode encapsula o estado de cada nó — sem acesso externo direto
    a children e is_end evita corrupção da invariante is_end.
    Métodos públicos (insert, search, autocomplete) garantem que o estado
    só evolui por transições válidas.

  GraphAdjList / GraphAdjMatrix:
    O estado (adj, index, mat) só é modificado via add_vertex/add_edge.
    Isso garante que index e mat permaneçam sempre consistentes —
    invariante que seria trivialmente violada com acesso direto a self.mat.

  Integração (11.py):
    find_vertices_by_prefix usa as APIs públicas de Trie e GraphAdjList,
    sem saber como cada estrutura é implementada internamente.
    Trocar GraphAdjList por GraphAdjMatrix exigiria apenas mudar uma linha.
""")
