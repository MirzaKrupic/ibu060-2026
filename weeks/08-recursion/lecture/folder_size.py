import os
import tempfile


def folder_size(path):
    total = 0
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full):
            total += folder_size(full)
        else:
            total += os.path.getsize(full)
    return total


def folder_size_loop(path):
    total = 0
    todo = [path]
    while todo:
        cur = todo.pop()
        for name in os.listdir(cur):
            full = os.path.join(cur, name)
            if os.path.isdir(full):
                todo.append(full)
            else:
                total += os.path.getsize(full)
    return total


# A small folder tree to try both versions on: Project, with docs, images and data inside
root = tempfile.mkdtemp()
for folder, files in {"docs/images": {"logo.png": 9000}, "docs": {"guide.pdf": 40000}, "data": {"scores.csv": 5000}, ".": {"main.py": 2000}}.items():
    os.makedirs(os.path.join(root, folder), exist_ok=True)
    for name, size in files.items():
        with open(os.path.join(root, folder, name), "w") as f:
            f.write("x" * size)

print("Recursion:", folder_size(root))
print("Loop:     ", folder_size_loop(root))
