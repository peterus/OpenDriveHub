# Documentation website

<https://peterus.github.io/OpenDriveHub/> is built from the `.md` files of this
repository. Each file stays next to what it describes, so it can be read on
GitHub, on the website and by an AI agent. There is no second copy.

```bash
uv run --no-project --with-requirements tools/docs_site/requirements.txt \
    python tools/docs_site/build.py
python3 -m http.server -d build/site 8000
```

- **New page:** write the `.md` file where it belongs and add it to `nav` in
  `mkdocs.yml`. Files that are not listed there are not published.
- **Links:** always relative, also to source files and folders. On the website,
  links to anything that is not a page lead to GitHub.
- **Lists:** indent code blocks and nested lists inside a list with 4 spaces;
  MkDocs needs it, GitHub accepts it. The build checks it.
- **Pictures:** PNG, JPG or SVG in an `images/` folder next to the page.
- **AI agents:** `AGENTS.md` has the rules for working in the repository;
  [`llms.txt`](https://peterus.github.io/OpenDriveHub/llms.txt) on the website
  lists all pages with links to their Markdown text.

CI builds the website for every pull request and fails on a broken link. A push
to `main` publishes it (`.github/workflows/docs.yml`).
