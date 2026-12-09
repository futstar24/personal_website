"""Export the Flask page and public assets for static hosting."""

from pathlib import Path
import shutil

from flask import render_template

from app import app


def build():
    output = Path(__file__).resolve().parent / "docs"
    output.mkdir(exist_ok=True)
    with app.test_request_context("/"):
        html = render_template("index.html")
    # Relative URLs work under a GitHub Pages repository subpath, too.
    html = html.replace('"/static/', '"static/')
    (output / "index.html").write_text(html, encoding="utf-8")
    shutil.copytree(app.static_folder, output / "static", dirs_exist_ok=True)
    (output / ".nojekyll").touch()
    print(f"Static site exported to {output}")


if __name__ == "__main__":
    build()
