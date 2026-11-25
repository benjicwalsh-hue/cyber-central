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
    py5.size(500, 500)

def draw():
    py5.background(20, 24, 40)
    py5.fill(255)
    py5.rect(250, 250, 30, 50)
    products_page.draw()

py5.run_sketch()
