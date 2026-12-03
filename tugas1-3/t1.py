import tree_sitter_python as tspython
from tree_sitter import Language, Parser

parser = Parser(Language(tspython.language()))

daftar = [
    b"def sapa(nama):\n    return nama\n",
    b"if x > 1:\n    y = 1\nelse:\n    y = 2\n",
    b"class Kucing:\n    def meong(self):\n        return 1\n",
    b"def sapa(nama)\n    return nama\n",
]

def cari_error(n):
    if n.type == "ERROR" or n.is_missing:
        print("ketemu:", n.type, "MISSING" if n.is_missing else "ERROR", "di", n.start_point)
    for c in n.children:
        cari_error(c)
        
def cetak(n, depth=0, field=None):
    label = f"{field}: " if field else ""
    jenis = "" if n.is_named else "  (anonim)"
    print("  " * depth + label + n.type + jenis)
    for i, c in enumerate(n.children):
        cetak(c, depth + 1, n.field_name_for_child(i))

for kode in daftar:
    tree = parser.parse(kode)
    print("=====", kode)
    print(tree.root_node)
    f = tree.root_node.children[0]
    print("children:", [(c.type, "bernama" if c.is_named else "anonim") for c in f.children])
    print("named_children:", [c.type for c in f.named_children])
    print("has_error:", tree.root_node.has_error)
    cetak(tree.root_node)
    cari_error(tree.root_node)

