import tkinter as tk
import tkinter.messagebox as mb
import random


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.x = 0
        self.y = 0


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        self.root = self._insert(self.root, val)

    def _insert(self, node, val):
        if node is None:
            return Node(val)
        if val <= node.val:
            node.left = self._insert(node.left, val)
        else:
            node.right = self._insert(node.right, val)
        return node

    def count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def depth(self, node=None):
        if node is None:
            node = self.root
        if node is None:
            return 0
        return 1 + max(self.depth(node.left), self.depth(node.right))


class TreeVisualizer:
    def __init__(self, canvas, width, height):
        self.canvas = canvas
        self.canvas_w = width
        self.canvas_h = height

    def assign_positions(self, node, depth=0, x_min=0, x_max=1, min_gap=0.02):
        if node is None:
            return

        node.y = depth

        if node.left is None and node.right is None:
            node.x = (x_min + x_max) / 2
            return

        left_count = node.left.count if hasattr(node.left, 'count') else 0
        right_count = node.right.count if hasattr(node.right, 'count') else 0

        total = left_count + right_count if left_count + right_count > 0 else 1

        left_max = x_min + (left_count / total) * (x_max - x_min) if node.left else x_min
        right_min = x_min + (left_count / total) * (x_max - x_min) if node.right else x_max

        self.assign_positions(node.left, depth + 1, x_min, left_max, min_gap)
        self.assign_positions(node.right, depth + 1, right_min, x_max, min_gap)

        if node.left and node.right:
            node.x = (node.left.x + node.right.x) / 2
        elif node.left:
            node.x = node.left.x + min_gap
        elif node.right:
            node.x = node.right.x - min_gap
        else:
            node.x = (x_min + x_max) / 2

    def scale_positions(self, node, max_depth):
        if node is None:
            return
        node.x = 50 + node.x * (self.canvas_w - 100)
        node.y = 50 + node.y / max_depth * (self.canvas_h - 100)
        self.scale_positions(node.left, max_depth)
        self.scale_positions(node.right, max_depth)

    def draw(self, node, parent=None):
        if node is None:
            return

        if parent is None:
            color = "gray"
        elif node == parent.left:
            color = "red"
        else:
            color = "blue"

        if node.left:
            self.canvas.create_line(node.x, node.y, node.left.x, node.left.y)
            self.draw(node.left, node)

        if node.right:
            self.canvas.create_line(node.x, node.y, node.right.x, node.right.y)
            self.draw(node.right, node)

        r = 20
        self.canvas.create_oval(node.x - r, node.y - r, node.x + r, node.y + r, fill=color)
        self.canvas.create_text(node.x, node.y, text=str(node.val), fill="white")


class BSTVisualizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BST Visualization - OOP Version")

        self.mode = tk.StringVar(value="R")

        self.frame = tk.Frame(root)
        self.frame.pack(pady=10)

        tk.Radiobutton(self.frame, text="Random Numbers (1-1000)", variable=self.mode, value="R").grid(row=0, column=0, sticky="w")
        tk.Radiobutton(self.frame, text="Input Numbers", variable=self.mode, value="I").grid(row=1, column=0, sticky="w")

        tk.Label(self.frame, text="(10-30) numbers").grid(row=0, column=1)
        self.slider = tk.Scale(self.frame, from_=10, to=30, orient="horizontal")
        self.slider.set(15)
        self.slider.grid(row=0, column=2)

        tk.Label(self.frame, text="Numbers (comma separated)").grid(row=1, column=1)
        self.entry = tk.Entry(self.frame, width=40)
        self.entry.grid(row=1, column=2, padx=5)

        self.result_label = tk.Label(root, text="Result:", font=("Arial", 12))
        self.result_label.pack(pady=3)

        self.legend = tk.Label(root, text="gray = starting   red = left   blue = right", font=("Arial", 10))
        self.legend.pack(pady=3)

        tk.Button(root, text="Build Tree", command=self.build).pack(pady=5)

        self.CANVAS_W = 1000
        self.CANVAS_H = 600
        self.canvas = tk.Canvas(root, width=self.CANVAS_W, height=self.CANVAS_H, bg="white")
        self.canvas.pack()

    def build(self):
        if self.mode.get() == "R":
            nums = [random.randint(1, 1000) for _ in range(self.slider.get())]
        else:
            txt = self.entry.get().strip()
            try:
                nums = [int(x.strip()) for x in txt.split(",")]
                if not (10 <= len(nums) <= 30):
                    mb.showerror("Error", "Enter 10-30 numbers.")
                    return
            except:
                mb.showerror("Error", "Invalid input.")
                return

        self.result_label.config(text=f"Result: {nums}")
        self.canvas.delete("all")

        bst = BinarySearchTree()
        for num in nums:
            bst.insert(num)

        visual = TreeVisualizer(self.canvas, self.CANVAS_W, self.CANVAS_H)

        depth = bst.depth(bst.root) - 1
        visual.assign_positions(bst.root)
        visual.scale_positions(bst.root, depth)
        visual.draw(bst.root)


if __name__ == "__main__":
    root = tk.Tk()
    BSTVisualizerApp(root)
    root.mainloop()
