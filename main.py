"""
Cyber Central
main.py
Main.py is the file that is actally run and combines every single other file. 

Authors:
    - Isaac Allen (email)
    - Zack Orton (email)
    - Benji Walsh (benjicwlash@gmail.com)

11/24/26
"""

#===== IMPORTS =====
import py5
from screens import products_page

def setup():
    py5.size(py5.display_width, py5.display_height)
    py5.window_title("Cyber Central")
    products_page.load_assets()

def draw():
    products_page.draw()

py5.run_sketch()
