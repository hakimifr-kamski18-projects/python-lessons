# Python from Zero

A self-paced beginner course in Python for people who have never written code before.

It is built with [Astro](https://astro.build) and [Starlight](https://starlight.astro.build). Every unit has three pages for the learner: a Lesson that explains the concepts, an Exercises page to practice them, and a Solutions page that walks through the answers and explains why they work.

## Running locally

The project uses [bun](https://bun.sh), pinned to the version in the deploy workflow.

```sh
bun install
bun run dev        # http://localhost:4321
```

```sh
bun run build      # writes the static site to dist/
bun run preview    # serves dist/ so you can inspect the production build
```

Bun runs Astro directly, so Node is not required.

Deployment happens automatically via `.github/workflows/deploy.yml`, which builds and publishes to GitHub Pages on every push to `main` using `bun install --frozen-lockfile`. `configure-pages` sets the site URL and base path automatically. To enable it for a repository, turn on **Settings -> Pages -> Source -> GitHub Actions**.

## Project layout

```text
python-course/
  astro.config.mjs                    site title, sidebar, deploy paths
  src/content/docs/
    index.mdx                         home page
    00-setup/                         one folder per unit, in learning order
      lesson.md                       concepts and examples
      exercises.md                    practice problems
      solutions.md                    worked answers and explanations
    ...
    12-inheritance/                   final unit
    cheat-sheets/                     quick reference, glossary, error guide
  public/code/00-setup/*.py           runnable Python example files, one folder per unit
  .github/workflows/deploy.yml        builds and deploys to GitHub Pages
```

The sidebar is generated automatically from the unit folders in `src/content/docs/`. Each unit's display name comes from `SHORT_NAMES` in `astro.config.mjs` (falling back to the `title` in `lesson.md`), and each unit's three pages are ordered via `sidebar.order` (`1` for Lesson, `2` for Exercises, `3` for Solutions).

Every markdown page needs a `title` in its frontmatter. Starlight renders that title as the page heading, so the body should not start with a top-level `#` heading.

## The units

| Unit | Title | What you learn | Prereq |
| --- | --- | --- | --- |
| 00 | Setup | Running a `.py` file, using the console, and reading errors | none |
| 01 | Values and variables | Storing values, basic arithmetic, types, and f-strings | 00 |
| 02 | Text and input | Strings, indexing, slicing, string methods, and `input()` | 01 |
| 03 | Making decisions | Comparisons, boolean logic, and `if` / `elif` / `else` | 02 |
| 04 | Repetition | `for` and `while` loops, iteration, accumulators, `break` and `continue` | 03 |
| 05 | Exceptions | Reading exceptions, `try` / `except`, validation loops, and `raise` | 04 |
| 06 | Lists | Ordered collections, slicing, mutability, list methods, and iteration | 05 |
| 07 | Functions | Defining reusable functions, parameters, return values, and scope | 06 |
| 08 | Dictionaries and tuples | Key-value lookup, counting patterns, tuples, and unpacking | 07 |
| 09 | Files and errors | Reading and writing files safely, handling file errors | 08 |
| 10 | Modules | Using the standard library, JSON, and splitting code across files | 09 |
| 11 | Classes | Defining your own types with attributes and methods | 10 |
| 12 | Inheritance | Child classes, overriding methods, `super()`, and where to go next | 11 |
