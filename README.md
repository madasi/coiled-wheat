# Coiled Wheat

A tiny, no-dependency Python utility for generating project codenames.

Coiled Wheat pairs an adjective with a noun to produce short, memorable names for projects, experiments, infrastructure, and whatever else needs a codename.
The included noun wordlist was chosen to contain drawable nouns to make codenames something that could be turned into an icon, logo, or mascot if desired.

Sometimes you get **Brass Badger**. Sometimes you get **Quiet Lantern**. Either way, it's better than naming everything `test-project-3`.

## Features

- **Random combinations** — adjective + noun, generated on demand.
- **Alliteration** — optionally generate same-initial pairs.
- **No repeats** — names you've reserved won't be suggested again.
- **Reproducible output** — use a numeric seed to get the same sequence again.
- **Editable word lists** — customize the adjectives and nouns to suit your taste.
- **Built-in validation** — inspect word lists, duplicates, and available combinations.

No third-party dependencies. Just Python and a couple of text files.

## Requirements

- Python 3.8+
- No external packages required.

## Usage

Run the generator from the repository directory:

```bash
python3 codename.py
```

By default, five candidates are generated.

### Generate more names

```bash
python3 codename.py -n 10
```

### Generate alliterative names

```bash
python3 codename.py --alliterate
```

Examples might include `Brass Badger`, `Copper Crane`, or `Misty Marten`.

### Reserve a name

Once you've found a keeper, record it so it won't appear in future suggestions:

```bash
python3 codename.py --use "Brass Badger"
```

Reserved names are stored in `used.txt`.

### View reserved names

```bash
python3 codename.py --list-used
```

### Reproduce a generation

Supply a numeric seed to make the output repeatable:

```bash
python3 codename.py --seed 42
```

### Check the word lists

```bash
python3 codename.py --check
```

This reports word counts, possible combinations, alliterative combinations, and potential word-list issues.

## Customization

The generator uses two plain-text word lists:

| File | Purpose |
|---|---|
| `adjectives.txt` | Descriptive words |
| `nouns.txt` | Concrete objects, animals, and other things |

Add, remove, or rearrange entries to change the kinds of names it produces.

Each file supports comments (lines beginning with `#`) and blank lines. Duplicate entries are automatically ignored.

After making changes, run `--check` to inspect the resulting word lists.

## Project Structure

```text
coiled-wheat/
├── adjectives.txt
├── codename.py
├── nouns.txt
├── used.txt
└── README.md
```

`used.txt` is the local record of names you've claimed. It is created or updated automatically when you reserve a name.

## A Name for Everything

Use it for project codenames, infrastructure experiments, side projects, prototypes, or anything else that deserves a name before it has a proper one.

Happy naming.
