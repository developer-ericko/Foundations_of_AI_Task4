from collections import deque
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# ── 1. Define the Graph ───────────────────────────────────────
# Adjacency list representation (undirected graph)
GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F", "G"],
    "D": ["B", "H"],
    "E": ["B", "I"],
    "F": ["C"],
    "G": ["C", "J"],
    "H": ["D"],
    "I": ["E", "J"],
    "J": ["G", "I"],   # ← GOAL node
}

START_NODE = "A"
GOAL_NODE  = "J"
# ALGORITHM 1 – BREADTH-FIRST Search

def bfs(graph, start, goal):
    """
    Breadth-First Search from `start` to `goal`.

    Returns
    -------
    path       : list of nodes from start → goal
    visited    : list of all nodes in the order they were explored
    """
    # Queue stores (current_node, path_so_far)
    queue = deque([(start, [start])])
    visited_order = []
    while queue:
        current, path = queue.popleft()   # FIFO – oldest item first

        if current in visited_order:
            continue
        visited_order.append(current)
        print(f"  [BFS] Visiting: {current}  |  Path so far: {' → '.join(path)}")
        if current == goal:               # goal found!
            return path, visited_order
        # Enqueue all unvisited neighbours
        for neighbour in graph[current]:
            if neighbour not in visited_order:
                queue.append((neighbour, path + [neighbour]))
    return None, visited_order   # goal not reached
# ALGORITHM 2 – DEPTH-FIRST SEARCH (DFS)
def dfs(graph, start, goal):
    # Stack stores (current_node, path_so_far)
    stack = [(start, [start])]
    visited_order = []          # records exploration order

    while stack:
        current, path = stack.pop()       # LIFO – newest item first
        if current in visited_order:
            continue
        visited_order.append(current)
        print(f"  [DFS] Visiting: {current}  |  Path so far: {' → '.join(path)}")
        if current == goal:               # goal found!
            return path, visited_order

        # Push neighbours in REVERSE order so leftmost is explored first
        for neighbour in reversed(graph[current]):
            if neighbour not in visited_order:
                stack.append((neighbour, path + [neighbour]))
    return None, visited_order   # goal not reachable
# ── 3. Run Both Searches ──────────────────────────────────────
print("=" * 60)
print(f"  Graph Search  |  Start: {START_NODE}  →  Goal: {GOAL_NODE}")
print("=" * 60)

print(f"\n── Breadth-First Search (BFS) ──────────────────────────")
bfs_path, bfs_visited = bfs(GRAPH, START_NODE, GOAL_NODE)

print(f"\n── Depth-First Search (DFS) ────────────────────────────")
dfs_path, dfs_visited = dfs(GRAPH, START_NODE, GOAL_NODE)

# ── 4. Print Results ──────────────────────────────────────────
print("\n" + "=" * 60)
print("  RESULTS")
print("=" * 60)

print(f"\nBFS Solution Path  : {' → '.join(bfs_path)}")
print(f"BFS Nodes Explored : {len(bfs_visited)}  {bfs_visited}")

print(f"\nDFS Solution Path  : {' → '.join(dfs_path)}")
print(f"DFS Nodes Explored : {len(dfs_visited)}  {dfs_visited}")

print(f"\nPath lengths – BFS: {len(bfs_path) - 1} edges  |  "
      f"DFS: {len(dfs_path) - 1} edges")


# ── 5. Visualise Both Search Results ─────────────────────────
def draw_search_graph(ax, graph, path, visited, title, path_colour):
    """
    Draw the graph on `ax`, highlighting the explored nodes and
    the final solution path.
    """
    G = nx.Graph()
    for node, neighbours in graph.items():
        for nb in neighbours:
            G.add_edge(node, nb)

    # Fixed layout for consistent display
    pos = nx.spring_layout(G, seed=7)

    # Node colours
    node_colours = []
    for node in G.nodes():
        if node == path[0]:
            node_colours.append("#27AE60")    # green  – start
        elif node == path[-1]:
            node_colours.append("#E74C3C")    # red    – goal
        elif node in path:
            node_colours.append(path_colour)  # solution path nodes
        elif node in visited:
            node_colours.append("#BDC3C7")    # grey   – visited but not on path
        else:
            node_colours.append("#ECF0F1")    # white  – not explored

    # Edge colours – highlight path edges
    path_edges = list(zip(path[:-1], path[1:]))
    edge_colours = [
        path_colour if (u, v) in path_edges or (v, u) in path_edges
        else "#BDC3C7"
        for u, v in G.edges()
    ]
    edge_widths = [
        3.5 if (u, v) in path_edges or (v, u) in path_edges else 1.0
        for u, v in G.edges()
    ]

    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colours,
                           node_size=700, edgecolors="#555555", linewidths=1.2)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=11,
                            font_weight="bold", font_color="#2C3E50")
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=edge_colours,
                           width=edge_widths)
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.axis("off")

    # Annotate solution path
    ax.text(0.5, -0.08,
            f"Path: {' → '.join(path)}  ({len(path)-1} edges)",
            transform=ax.transAxes, ha="center", fontsize=9,
            color=path_colour, fontweight="bold")


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle(
    f"BFS vs DFS  |  Start: {START_NODE}  →  Goal: {GOAL_NODE}",
    fontsize=15, fontweight="bold", y=1.01
)

draw_search_graph(ax1, GRAPH, bfs_path, bfs_visited,
                  "Breadth-First Search (BFS)\n"
                  "Explores level-by-level → Shortest path guaranteed",
                  "#2980B9")

draw_search_graph(ax2, GRAPH, dfs_path, dfs_visited,
                  "Depth-First Search (DFS)\n"
                  "Explores depth-first → Shortest path NOT guaranteed",
                  "#8E44AD")

# Shared legend
legend_patches = [
    mpatches.Patch(color="#27AE60", label="Start node"),
    mpatches.Patch(color="#E74C3C", label="Goal node"),
    mpatches.Patch(color="#2980B9", label="BFS solution path"),
    mpatches.Patch(color="#8E44AD", label="DFS solution path"),
    mpatches.Patch(color="#BDC3C7", label="Visited (not on path)"),
]
fig.legend(handles=legend_patches, loc="lower center", ncol=5,
           fontsize=10, framealpha=0.9, bbox_to_anchor=(0.5, -0.04))

plt.tight_layout()
plt.savefig("bfs_dfs_search.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nSearch visualisation saved → bfs_dfs_search.png")
print("\nDone! ✓")
