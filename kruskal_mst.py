import tkinter as tk
from tkinter import ttk, messagebox
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Global Graph Object Initialization
g = None  # Set to None initially

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self, u, v, w):
        self.graph.append([u, v, w])

    def find_parent(self, parent, node):
        if parent[node] == node:
            return node
        return self.find_parent(parent, parent[node])

    def union(self, parent, rank, x, y):
        root_x = self.find_parent(parent, x)
        root_y = self.find_parent(parent, y)
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1

    def kruskal_mst(self):
        self.graph = sorted(self.graph, key=lambda item: item[2])
        parent = [i for i in range(self.V)]
        rank = [0] * self.V
        result = []

        for edge in self.graph:
            u, v, w = edge
            root_u = self.find_parent(parent, u)
            root_v = self.find_parent(parent, v)

            if root_u != root_v:
                result.append((u, v, w))
                self.union(parent, rank, root_u, root_v)

        return result

def initialize_graph():
    """ Ensures global graph 'g' is initialized before use """
    global g
    try:
        vertices = int(entry_vertices.get())
        g = Graph(vertices)  # Now correctly initialized
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "⏳ Graph Initialized! Start adding edges.\n")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid integer for vertices!")

def add_edge():
    """ Adds an edge to the graph """
    global g
    if g is None:
        messagebox.showerror("Error", "Initialize graph first!")
        return

    try:
        u = int(entry_u.get())
        v = int(entry_v.get())
        w = int(entry_w.get())

        if u < g.V and v < g.V:
            g.add_edge(u, v, w)
            output_box.insert(tk.END, f"✅ Added: {u} -- {v} (Weight: {w})\n")
        else:
            messagebox.showerror("Error", "Vertex index out of range!")
    except ValueError:
        messagebox.showerror("Error", "Enter valid integers.")

def show_result():
    """ Generates MST and displays results """
    global g
    if g is None:
        messagebox.showerror("Error", "Initialize graph first!")
        return

    output_box.delete("1.0", tk.END)
    mst_edges = g.kruskal_mst()
    output_box.insert(tk.END, "⭐ **Minimum Spanning Tree:**\n")
    
    for u, v, w in mst_edges:
        output_box.insert(tk.END, f"➡ {u} -- {v} (Weight: {w})\n")

    graph_draw(mst_edges)

def graph_draw(mst_edges):
    """ Displays the MST visually """
    global g
    if g is None:
        messagebox.showerror("Error", "Initialize graph first!")
        return

    G = nx.Graph()
    for u, v, w in g.graph:
        G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G)
    labels = {(u, v): w for u, v, w in g.graph}

    fig, ax = plt.subplots(figsize=(6, 6))
    
    # Draw full graph in gray
    nx.draw(G, pos, with_labels=True, node_color="lightgray", edge_color="gray", node_size=2000, font_size=12, ax=ax)
    
    # Highlight MST in red
    mst_G = nx.Graph()
    mst_G.add_weighted_edges_from(mst_edges)
    nx.draw(mst_G, pos, with_labels=True, node_color="lightblue", edge_color="red", node_size=2000, font_size=12, width=2.5, ax=ax)

    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=10, ax=ax)
    
    ax.set_title("Graph Representation of MST")

    # Embed Matplotlib Figure into Tkinter Window
    canvas = FigureCanvasTkAgg(fig, master=frame_graph)
    canvas.draw()
    canvas.get_tk_widget().pack()

# GUI Setup
root = tk.Tk()
root.title("Kruskal's Algorithm MST")
root.geometry("600x500")
root.configure(bg="#f0f0f0")

frame1 = ttk.Frame(root, padding=10)
frame1.pack(pady=10)

ttk.Label(frame1, text="Number of Vertices:").grid(row=0, column=0)
entry_vertices = ttk.Entry(frame1, width=5)
entry_vertices.grid(row=0, column=1)
entry_vertices.insert(0, "4")
ttk.Button(frame1, text="Initialize Graph", command=initialize_graph).grid(row=0, column=2, padx=5)

ttk.Label(frame1, text="Add Edge (u, v, w):").grid(row=1, column=0)
entry_u = ttk.Entry(frame1, width=5)
entry_v = ttk.Entry(frame1, width=5)
entry_w = ttk.Entry(frame1, width=5)
entry_u.grid(row=1, column=1)
entry_v.grid(row=1, column=2)
entry_w.grid(row=1, column=3)
ttk.Button(frame1, text="Add Edge", command=add_edge).grid(row=1, column=4, padx=5)

frame2 = ttk.Frame(root, padding=10)
frame2.pack()

output_box = tk.Text(frame2, width=50, height=10, font=("Arial", 12), bg="#e6e6e6")
output_box.pack(pady=10)

frame3 = ttk.Frame(root, padding=10)
frame3.pack()

ttk.Button(frame3, text="Generate MST", command=show_result).pack(side=tk.LEFT, padx=5)

frame_graph = ttk.Frame(root, padding=10)
frame_graph.pack()

root.mainloop()