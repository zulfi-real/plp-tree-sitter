import sys
from pathlib import Path
import tree_sitter_python as tspython
from tree_sitter import Language, Parser, Query, QueryCursor

PY = Language(tspython.language())
parser = Parser(PY)

Q_TODO = Query(PY, '((comment) @c (#match? @c "TODO|FIXME"))')
Q_FUNC = Query(PY, "(function_definition name: (identifier) @nama) @fungsi")

BATAS_BARIS = 30
FOLDER_LEWAT = {"venv", ".venv", ".git", "node_modules", "__pycache__"}

def cari_error(node):
    if node.is_error or node.is_missing:
        return node
    for child in node.children:
        if child.has_error or child.is_missing:
            hasil = cari_error(child)
            if hasil is not None:
                return hasil
    return None

def cek_file(path):
    tree = parser.parse(path.read_bytes())

    # FITUR 1
    for node in QueryCursor(Q_TODO).captures(tree.root_node).get("c", []):
        teks = node.text.decode(errors="replace").strip()
        print(f"{path}:{node.start_point[0] + 1}: {teks}")

    # FITUR 2
    for _, cap in QueryCursor(Q_FUNC).matches(tree.root_node):
        fungsi = cap["fungsi"][0]
        nama = cap["nama"][0].text.decode(errors="replace")
        jumlah = fungsi.end_point[0] - fungsi.start_point[0] + 1
        if jumlah > BATAS_BARIS:
            print(f"{path}:{fungsi.start_point[0] + 1}: fungsi {nama} panjang ({jumlah} baris)")

    # FITUR 3
    if tree.root_node.has_error:
        salah = cari_error(tree.root_node)
        if salah is not None:
            jenis = "MISSING" if salah.is_missing else "ERROR"
            print(f"{path}:{salah.start_point[0] + 1}: sintaks bermasalah ({jenis})")

if len(sys.argv) != 2:
    sys.exit("pemakaian: python cek.py <folder>")

for path in sorted(Path(sys.argv[1]).rglob("*.py")):
    if FOLDER_LEWAT.intersection(path.parts):
        continue
    cek_file(path)
