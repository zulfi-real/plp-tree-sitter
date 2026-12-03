import os
import numpy as np
from pathlib import Path
from os.path import join, exists

def tambah(a, b):
    return a + b

def kali(a, b, c=2):
    print(a, b)
    return a * b * c

def kosong():
    print("halo")
    x = len([1, 2])
    return x

class Kucing:
    def meong(self):
        print("meong")
        return 1
