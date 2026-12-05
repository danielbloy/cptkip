# Building this site

This site is built with [Zensical](https://zensical.org/), from the makers
of Material for MkDocs. Zensical reads the same `mkdocs.yml` as MkDocs. Its
pages are in `docs/`, and its settings in `mkdocs.yml`.

## Building locally

```bash
pip install -r requirements-docs.txt
zensical serve
```

Then open <http://127.0.0.1:8000/>. The site rebuilds as you save.

To build the site into `site/`, as CI does:

```bash
zensical build --strict --clean
```

`--strict` turns warnings, such as a broken link, into errors. `--clean`
builds from scratch rather than from Zensical's cache in `.cache/`.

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

## Keeping the guides up to date

The guides and getting-started pages are written by hand, so they do not
change when the code does. When you change how something behaves, check its
guide too:

| When you change                                   | Check                                                        |
|---------------------------------------------------|--------------------------------------------------------------|
| `cptkip/<module>/`                                | `docs/guides/<module>.md`, and `docs/reference/<module>.md` for new or renamed files |
| A setting read from `config.py` or `device.py`    | `docs/getting-started/configuration.md`, `docs/guides/zero.md` |
| The libraries a module imports                    | The table in `docs/getting-started/installing.md`            |
| `examples/`                                       | The page for its folder in `docs/examples/`                  |
| `validate/`                                       | `docs/validation/index.md`                                   |
| `microcontrollers/`                               | `docs/validation/microcontrollers.md`, `docs/validation/performance.md` |
| `package.py` or the release steps                 | `docs/development/packaging.md`                              |
| Tests, lint or CI commands                        | `docs/development/index.md`                                  |

## Publishing

The `docs` workflow, `.github/workflows/docs.yml`, builds the site on every
pull request and push. Every push to `main`, or a run started by hand on
`main`, also publishes it to GitHub Pages.

The first time, turn on Pages for the repository: in **Settings → Pages**,
set **Source** to **GitHub Actions**.
