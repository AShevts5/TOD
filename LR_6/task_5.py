import os

def print_docs(directory):
    if not os.path.exists(directory):
        print(f"Такого пути нет: {directory}")
        return

    if os.path.isfile(directory):
        print(f"Это файл, а не папка: {directory}")
        return

    directory = os.path.abspath(directory)

    for root, dirs, files in os.walk(directory):
        dirs.sort()
        relative = os.path.relpath(root, directory)
        depth = 0 if relative == "." else relative.count(os.sep) + 1
        indent = "    " * depth

        folder_name = os.path.basename(root) or root
        print(f"{indent}{folder_name}/")

        for name in sorted(files):
            print(f"{indent}    {name}")


if __name__ == "__main__":
    path = input("Введите путь к папке: ").strip().strip('"')
    print_docs(path)