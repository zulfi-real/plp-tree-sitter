import sys
import tree_sitter_python as tspython
from tree_sitter import Language, Parser

parser = Parser(Language(tspython.language()))

def jelajah(cursor):
    kedalaman = 0
    selesai = False
    while not selesai:
        node = cursor.node
        if node.is_named:
            baris, kolom = node.start_point
            field = cursor.field_name
            label = f"{field}: " if field else ""
            print("  " * kedalaman + f"{label}{node.type} [{baris + 1}:{kolom}]")
        if cursor.goto_first_child():
            if node.is_named:
                kedalaman += 1
            continue
        while True:
            if cursor.goto_next_sibling():
                break
            if not cursor.goto_parent():
                selesai = True
                break
            if cursor.node.is_named:
                kedalaman -= 1

with open(sys.argv[1], "rb") as f:
    tree = parser.parse(f.read())
jelajah(tree.walk())
