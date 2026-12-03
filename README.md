# From script to shareable report

*A show-and-tell for Python people meeting Quarto*

You already write good Python. This repo takes one small analysis and walks it through five stages, from a script that prints to the terminal to a published report with interactive tables. Each stage is a file in this folder, named `1-` through `5-`, so you can diff one file against the next.

For the rendered walkthrough, with live output from every stage, render `script-to-report.qmd`.

> **The dataset**
>
> `towny` ships with [Great Tables](https://posit-dev.github.io/great-tables/): all 414 of Ontario's municipalities, with census populations from 1996 to 2021, land area, website, and census division. It's adapted from the [Ontario municipalities example](https://posit-dev.github.io/great-tables/examples/social/ontario-municipalities/) in the Great Tables docs. Every stage uses [Polars](https://pola.rs/) and the same object names.

## Setup

```bash
uv sync
```

## The five stages

| Stage | File | What it shows |
|---|---|---|
| 1 | [`1-script.py`](1-script.py) | A plain script that prints to the terminal |
| 2 | [`2-renderable-script.py`](2-renderable-script.py) | The same script with `# %%` cell markers, rendered by Quarto |
| 3 | [`3-quarto-setup.qmd`](3-quarto-setup.qmd) | A `.qmd` with code chunks and inline code |
| 4 | [`4-growth-report.qmd`](4-growth-report.qmd) | A reader-facing report: front matter, callouts, Great Tables |
| 5 | [`5-final-report.qmd`](5-final-report.qmd) | The finished brief with interactive, linked tables, published to Posit Connect |

### Stage 1: The script you already have

`1-script.py` is a normal analysis script. It runs, it prints, and the result lives in your terminal.

```bash
uv run python 1-script.py
```

Nothing is wrong here. But try sending that output to a colleague. The numbers lack units, growth is a raw decimal, and the context lives in your head.

### Stage 2: Add cell markers and Markdown comments

The smallest possible step: put `# %%` above each chunk of code, and turn comments into Markdown with `# %% [markdown]`:

```python
# %% [markdown]
# ## The ten densest municipalities

# %%
densest = towny.sort("density_2021", descending=True).head(10)
```

Quarto can render the `.py` file as-is:

```bash
quarto render 2-renderable-script.py
```

You now get an HTML page with headings, prose, code, and the last expression of each cell **displayed as a table**, with no `print()`. You haven't left your editor or your `.py` file.

### Stage 3: Move to a `.qmd`

A `.qmd` file flips the emphasis: **Markdown is the default, and code lives in fenced chunks.** Chunk options go in `#|` comments:

````markdown
```{python}
#| label: densest-prep
densest = towny.sort("density_2021", descending=True).head(10)
top_name = densest.row(0, named=True)["name"]
```
````

The big unlock is **inline code**. Prose can drop computed values in with `` `{python} top_name` ``:

```markdown
**`{python} top_name`** is Ontario's densest municipality, at
**`{python} top_density`** people per km².
```

Change the data, re-render, and that paragraph rewrites itself.

### Stage 4: Make it read like a report

`4-growth-report.qmd` uses the same code, but now it's written for readers rather than for you. Three things change.

**Front matter does the formatting.** A title, subtitle, date, table of contents, numbered sections, a theme, and folded code all come from a few lines of YAML:

```yaml
title: "Ontario Municipal Growth Review"
subtitle: "Population change across Ontario's municipalities, 1996–2021"
date: today
format:
  html:
    toc: true
    number-sections: true
    code-fold: true
    theme: cosmo
```

**Callouts carry the headline.** Key findings go in a callout, filled with inline values so they stay current:

```markdown
::: {.callout-important}
## Key findings

1. **`{python} top_name`** is Ontario's densest municipality, ...
:::
```

**Great Tables replaces the raw DataFrame.** A DataFrame is fine for exploring. For readers, Great Tables turns it into a presentable table in small steps. Formats change how values *display*, while the underlying data stays numeric:

```python
(
    GT(densest, rowname_col="name")
    .tab_stubhead(label="Municipality")
    .cols_label(
        census_div="Census division",
        population_2021="Population",
        density_2021="People per {{km^2}}",
        pop_change_1996_2021_pct="25-year change",
    )
    .fmt_integer(columns=["population_2021", "density_2021"])
    .fmt_percent(columns="pop_change_1996_2021_pct", decimals=1, force_sign=True)
)
```

Give a chunk a `tbl-` label and a `tbl-cap` caption, cite it from prose with `@tbl-densest`, and the numbering updates automatically.

### Stage 5: The full brief

`5-final-report.qmd` is the finished product. It adds stat cards, color scales, sparklines, and **interactive, linked tables** built with `GTI`, the interactive version of `GT`. Readers can select census divisions in one table to filter an explorer of every municipality, search, sort, and export to CSV.

Publishing is one command:

```bash
rsconnect deploy quarto 5-final-report.qmd
```

## Other things you get nearly free with Quarto

- **Tabsets**, **callouts**, **margin notes**, and **footnotes**.
- **Code folding**, so executives read the story and analysts open the code.
- **Cross-references** to tables, figures, and sections.
- **Parameters**, so one `.qmd` produces a report per region, year, or customer.
- **Multiple formats** from one source: add `pdf:` or `docx:` under `format:`, or turn the same file into slides with `revealjs`.

## Cheat sheet

| You do | What changes |
|---|---|
| `quarto render script.py` | Percent-format `.py` becomes HTML |
| `quarto render report.qmd` | Run code, weave in prose, produce HTML |
| `quarto preview report.qmd` | Live-reloading preview while you write |
| `quarto publish` | Push to Posit Connect, Quarto Pub, GitHub Pages, and more |

## Where to go next

- [Quarto: Get started](https://quarto.org/docs/get-started/)
- [Great Tables user guide](https://posit-dev.github.io/great-tables/user-guide/introduction.html)
