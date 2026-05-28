# Building the Documentation for the Spirit of Adventure Game Engine

The docs site uses markdown files in the `documentation` folder. Generated static files are
written to the `docs` folder.

On pushes to `main` that include Python or docs changes, GitHub Actions runs
`.github/workflows/docs.yml` to build and deploy the docs to GitHub Pages.

## Building the Docs Locally

To build docs locally, first install the dependencies in `requirements-docs.txt`,
and then run `mkdocs serve` to build the docs and serve them on a local server.

```bash
pip install -r requirements-docs.txt
mkdocs serve
```
