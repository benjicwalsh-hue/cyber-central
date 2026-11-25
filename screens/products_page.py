"""
Cyber Central
products_page.py
This is teh file that shows all the products. It is the main part of the program where the user will spend most of his or her time.

Authors:
    - Isaac Allen (email)
    - Zack Orton (email)
    - Benji Walsh (benjicwlash@gmail.com)

11/24/26
"""
#===== IMPORTS =====
import py5
from pathlib import Path

IMAGES = Path(__file__).parent.parent / "images"
logo = None

def load_assets():
    global logo
    logo = py5.load_image(str(IMAGES / "logo.png"))


def draw():
    py5.background(245, 245, 245)
    py5.fill(15, 35, 75)
    py5.rect(0, 0, py5.display_width, 60)
    py5.image(logo, py5.width / 10, 90, 50, 50)