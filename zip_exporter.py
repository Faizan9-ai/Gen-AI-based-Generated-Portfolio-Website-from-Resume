import zipfile
import os


def save_website_files(html_code, css_code, js_code):

    os.makedirs("output", exist_ok=True)

    with open("output/index.html", "w", encoding="utf-8") as file:
        file.write(html_code)

    with open("output/style.css", "w", encoding="utf-8") as file:
        file.write(css_code)

    with open("output/script.js", "w", encoding="utf-8") as file:
        file.write(js_code)


def create_zip_file():

    zip_path = "output/portfolio_website.zip"

    with zipfile.ZipFile(zip_path, "w") as zip_file:

        zip_file.write("output/index.html", "index.html")
        zip_file.write("output/style.css", "style.css")
        zip_file.write("output/script.js", "script.js")

    return zip_path