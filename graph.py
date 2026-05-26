class GraphAdjList:

    def __init__(self) -> None:
        self.adj: dict = {}

    def add_vertex(self, v) -> None:
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v, directed: bool = False) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if not directed and u not in self.adj[v]:
            self.adj[v].append(u)

    def has_edge(self, u, v) -> bool:
        return u in self.adj and v in self.adj[u]

    def vertices(self) -> list:
        return sorted(self.adj.keys())

    def edges(self, directed: bool = False) -> list[tuple]:
        seen: set = set()
        result = []
        for u in self.adj:
            for v in self.adj[u]:
                key = frozenset([u, v]) if not directed else (u, v)
                if key not in seen:
                    seen.add(key)
                    result.append((u, v))
        return result

    def to_mermaid(self, directed: bool = False) -> str:
        arrow = "-->" if directed else "---"
        lines = ["graph LR"]
        seen: set = set()
        for u in sorted(self.adj):
            for v in sorted(self.adj[u]):
                key = frozenset([u, v]) if not directed else (u, v)
                if key not in seen:
                    seen.add(key)
                    lines.append(f"  {u} {arrow} {v}")
        return "\n".join(lines)

    def __str__(self) -> str:
        lines = []
        for v in sorted(self.adj):
            lines.append(f"  {v}: {sorted(self.adj[v])}")
        return "\n".join(lines)

class GraphAdjMatrix:

    def __init__(self) -> None:
        self.index: dict = {}
        self.mat: list[list[int]] = []

    def add_vertex(self, v) -> None:
        if v not in self.index:
            n = len(self.index)
            self.index[v] = n
            for row in self.mat:
                row.append(0)
            self.mat.append([0] * (n + 1))

    def add_edge(self, u, v, directed: bool = False) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        i, j = self.index[u], self.index[v]
        self.mat[i][j] = 1
        if not directed:
            self.mat[j][i] = 1

    def has_edge(self, u, v) -> bool:
        if u not in self.index or v not in self.index:
            return False
        return self.mat[self.index[u]][self.index[v]] == 1

    def vertices(self) -> list:
        return sorted(self.index.keys())

    def __str__(self) -> str:
        verts = sorted(self.index, key=lambda v: self.index[v])
        header = "       " + "  ".join(f"{v:>3}" for v in verts)
        lines = [header, "       " + "---" * len(verts)]
        for u in verts:
            row = self.mat[self.index[u]]
            lines.append(f"  {u:>3} | " + "  ".join(f"{x:>3}" for x in row))
        return "\n".join(lines)
