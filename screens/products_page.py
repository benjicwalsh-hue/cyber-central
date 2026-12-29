"""
Cyber Central
products_page.py
This is the file that shows all the products. It is the main part of the program where the user will spend most of his or her time.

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

    #drawing the header
    header_height = 75

    #logo
    logo_height = header_height * .90
    logo_width = logo_height * 0.82
    py5.background(245, 245, 245)
    py5.fill(15, 35, 75)
    py5.rect(0, 0, py5.display_width, header_height)
    py5.image(logo, logo_width / 2, (header_height - logo_height) / 2, logo_width, logo_height)

    #sign in button
    sign_in_box_length = 90
    sign_in_box_height = 30
    py5.fill(185, 185, 185)
    py5.rect_mode(py5.RADIUS)
    py5.rect(py5.display_width * .9, header_height / 2, sign_in_box_length, sign_in_box_height)
    py5.fill(0, 0, 0)
    py5.text_size(50)
    py5.text_align(py5.CENTER, py5.CENTER)
    py5.text("Sign In", py5.display_width * .9, header_height * 0.45)

