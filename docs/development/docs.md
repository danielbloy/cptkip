# Building this site

This site is built with [MkDocs](https://www.mkdocs.org/) and the
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme.
Its pages are in `docs/`, and its settings in `mkdocs.yml`.

## Building locally

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000/>. The site rebuilds as you save.

To build the site into `site/`, as CI does:

```bash
mkdocs build --strict
```

`--strict` turns warnings, such as a broken link, into errors.

## Where the content comes from

Much of the site is taken from the repository when it is built, so it
cannot fall out of date:

- **Examples**, **device files**, **performance results**, `config.py`,
  the roadmap and the changelog are included from their files with
  [snippets](https://facelessuser.github.io/pymdown-extensions/extensions/snippets/):

    ```markdown
    ;--8<-- "examples/1 - Core/a_environment_log_and_memory.py"
    ```

    Paths are from the root of the repository. A missing file fails the
    build.

- The **API reference** is built from the docstrings by
  [mkdocstrings](https://mkdocstrings.github.io/). It reads the source
  without importing it, so no CircuitPython modules are needed. Docstrings
  use Sphinx-style fields, such as `:param name: ...`.

So when you add an example, add it to its page in `docs/examples/`. When
you add a module, add it to its page in `docs/reference/`.

## Publishing

The `docs` workflow, `.github/workflows/docs.yml`, builds the site on every
pull request and push. A push to `main`, or a run started by hand, also
publishes it to GitHub Pages.

The first time, turn on Pages for the repository: in **Settings → Pages**,
set **Source** to **GitHub Actions**.
