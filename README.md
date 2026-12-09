# Jack Lamberg — personal website

A small Flask site with a Jinja HTML template, plain CSS, and vanilla JavaScript.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```

Open http://127.0.0.1:5000. If port 5000 is occupied, add `--port 5001`.

## Edit

- `templates/index.html`: biography, research, publications, and projects.
- `static/css/style.css`: responsive styles, including print formatting.
- `static/js/main.js`: active navigation section.
- `static/files/jack-lamberg-cv.pdf`: downloadable CV.

Content reflects the supplied November 29, 2026 CV and statement of purpose. The application statement is not served by the website. Publication statuses and dates should be updated as they change. No project-specific links were supplied, so none are invented. The supplied headshot is served as an optimized JPEG in `static/images/jack-headshot.jpg`.

## Free hosting with GitHub Pages

The site needs no backend in production. Export it to static files:

```sh
python build_static.py
```

Commit and push the generated `docs/` folder along with the source to the
`futstar24/personal_website` GitHub repository. For GitHub Free, the repository
must be public to use Pages.

In the repository's **Settings → Pages**, select **Deploy from a branch**,
choose **main** and **/docs**, then save. After deployment, the site will be at
https://futstar24.github.io/personal_website/.

After editing the template or assets, run `python build_static.py` again and
commit and push the updated files. The exported folder contains only the public
page and static assets.

The Flask development server is for local use.
