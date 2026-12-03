# cek.py

Pemeriksa file Python berbasis tree-sitter. Melaporkan komentar TODO/FIXME, fungsi yang lebih dari 30 baris, dan file yang sintaksnya bermasalah.

## Instalasi

    python3 -m venv .venv
    source .venv/bin/activate
    pip install tree-sitter tree-sitter-python

## Menjalankan

    python cek.py <folder>

## Contoh output

    uji/panjang.py:1: fungsi panjang panjang (35 baris)
    uji/rusak.py:2: sintaks bermasalah (MISSING)
    uji/todo.py:1: # TODO: rapikan modul ini

## Catatan

Semua fungsi dihitung, termasuk method di dalam kelas dan fungsi bersarang. Jumlah baris mencakup docstring dan baris kosong di dalam fungsi. Folder venv, .venv, .git, node_modules, dan __pycache__ dilewati.
