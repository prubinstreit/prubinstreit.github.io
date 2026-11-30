# prubinstreit.github.io

Personal site of Philip Strumine — Lead Data Scientist & Applied Economist.
Live at **<https://prubinstreit.github.io>**.

Built with Jekyll and served by GitHub Pages. Every push to `master` triggers a
Pages build automatically; there is no deploy step and no staging environment,
so a push to `master` *is* a publish. If a build fails, Pages keeps serving the
previous version and emails the repository owner — check
`gh api repos/prubinstreit/prubinstreit.github.io/pages/builds/latest` rather
than assuming a green page means the push landed.

## Layout

| Path | What's in it |
|---|---|
| `_pages/` | Every page on the site; the URL comes from each file's `permalink` |
| `_data/navigation.yml` | The top navigation bar |
| `_config.yml` | Site title, description, author block, SEO defaults |
| `_layouts/`, `_includes/`, `_sass/` | Theme internals |
| `files/` | Résumé PDF, syllabi, the generated flight map |
| `images/` | Icons, profile photo, `og-card.png` (the 1200×630 social preview) |

## Running it locally

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>. `_config.dev.yml` holds local overrides.

## Editing

Most changes are one file in `_pages/`. To add a page, create the Markdown file
with `permalink:` front matter and add it to `_data/navigation.yml` if it should
appear in the nav. Pull requests run a build check (`.github/workflows/build.yml`)
that catches Jekyll errors and broken internal links before they reach `master`.

The flight map on `/passion-projects/` is generated output copied in from the
separate `flight_history` project; it is not built here.

## Credits

The theme is a detached fork of
[academicpages](https://github.com/academicpages/academicpages.github.io), itself
a fork of [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/)
© Michael Rose, MIT licensed — see `LICENSE`. Site content is not covered by
that licence.
