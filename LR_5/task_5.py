from pathlib import Path

base = Path(__file__).resolve().parent
input_path = base / "matrix.txt"
output_path = base / "adjacency_lists.txt"

with input_path.open(encoding="utf-8") as f:
    matrix = [list(map(int, row.split())) for row in f if row.strip()]

n = len(matrix)
if any(len(row) != n for row in matrix):
    raise ValueError("Братишка, матрица смежности должна быть квадратной")

# список смежности
graph = [
    [j for j, edge in enumerate(row) if edge]
    for row in matrix
]

lines = [f"{i} -> {neighbors}" for i, neighbors in enumerate(graph)]
output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("Списки смежности:")
for line in lines:
    print(line)