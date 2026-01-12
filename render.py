from jinja2 import Template
from playwright.sync_api import sync_playwright
from pathlib import Path

HTML = Template(open("templates/cover.html").read())
CSS = open("cover.css").read()

def render_cover(genre, title, author, image, output):
    image_uri = Path(image).absolute().as_uri()

    html = HTML.render(
        genre=genre,
        title=title,
        author=author,
        image=image_uri
    )

    temp = Path("temp.html")
    temp.write_text(
        html.replace("</head>", f"<style>{CSS}</style></head>")
    )

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width":1600, "height":2560})
        page.goto(temp.absolute().as_uri())
        page.screenshot(path=output)
        browser.close()
