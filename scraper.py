
from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    html = file.read()
Soup = BeautifulSoup(html, "html.parser")

print("NAME:",  Soup.h1.text)

print("PROFESSION:", Soup.p.text)

print("MY SKILLS:", Soup.ul.text )
