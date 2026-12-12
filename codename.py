#!/usr/bin/env python3
"""Random adjective + noun codename generator. Standard library only.

Word lists live next to this script in adjectives.txt and nouns.txt.
Names you adopt are recorded in used.txt and never offered again.

  python3 codename.py                  # 5 random candidates
  python3 codename.py -n 10            # 10 candidates
  python3 codename.py --alliterate     # same-initial pairs (e.g. Brass Badger)
  python3 codename.py --use "Brass Badger"   # mark a name as taken
  python3 codename.py --list-used
  python3 codename.py --check          # sanity-check the word lists
"""
import argparse
import random
import sys
from collections import Counter
from pathlib import Path


def load_words(path):
    """Return (unique words in file order, number of duplicate entries)."""
    words, seen, dupes = [], set(), 0
    for line in path.read_text(encoding="utf-8").splitlines():
        w = line.split("#", 1)[0].strip().lower()
        if not w:
            continue
        if w in seen:
            dupes += 1
            continue
        seen.add(w)
        words.append(w)
    return words, dupes


def load_used(path):
    if not path.exists():
        return set()
    lines = path.read_text(encoding="utf-8").splitlines()
    return {" ".join(l.lower().split()) for l in lines if l.strip()}


def make_name(adjs, nouns, used, alliterate, rng, tries=2000):
    for _ in range(tries):
        noun = rng.choice(nouns)
        if alliterate:
            pool = [a for a in adjs if a[0] == noun[0]]
            if not pool:
                continue
        else:
            pool = adjs
        name = f"{rng.choice(pool)} {noun}"
        if name not in used:
            return name
    return None


def check(adjs, nouns, adj_dupes, noun_dupes):
    print(f"adjectives: {len(adjs)} (duplicate entries ignored: {adj_dupes})")
    print(f"nouns:      {len(nouns)} (duplicate entries ignored: {noun_dupes})")
    print(f"total combinations: {len(adjs) * len(nouns):,}")
    a, n = Counter(w[0] for w in adjs), Counter(w[0] for w in nouns)
    allit = sum(a[c] * n[c] for c in a)
    print(f"alliterative combinations: {allit:,}")
    overlap = sorted(set(adjs) & set(nouns))
    if overlap:
        print("WARNING words in both lists:", ", ".join(overlap))
    bad = [w for w in adjs + nouns if not (w.isascii() and w.isalpha())]
    if bad:
        print("WARNING non-alphabetic words:", ", ".join(bad))
    short = sorted(c for c in n if a[c] < 3)
    if short:
        print("note: fewer than 3 adjectives for initials:", " ".join(short))


def main():
    ap = argparse.ArgumentParser(description="Adjective + noun codename generator.")
    ap.add_argument("-n", "--count", type=int, default=5, help="candidates to print")
    ap.add_argument("--alliterate", action="store_true", help="same-initial pairs")
    ap.add_argument("--use", metavar="NAME", help="record NAME in used.txt")
    ap.add_argument("--list-used", action="store_true")
    ap.add_argument("--check", action="store_true", help="validate word lists")
    ap.add_argument("--seed", type=int, help="seed for reproducible output")
    ap.add_argument("--dir", type=Path, default=Path(__file__).resolve().parent,
                    help="folder holding the word lists and used.txt")
    args = ap.parse_args()

    adjs, adj_dupes = load_words(args.dir / "adjectives.txt")
    nouns, noun_dupes = load_words(args.dir / "nouns.txt")
    used_path = args.dir / "used.txt"
    used = load_used(used_path)

    if args.check:
        check(adjs, nouns, adj_dupes, noun_dupes)
        return
    if args.list_used:
        print("\n".join(sorted(used)) or "(none yet)")
        return
    if args.use:
        name = " ".join(args.use.lower().split())
        if name in used:
            print(f"already used: {name.title()}")
            return
        parts = name.split()
        if len(parts) != 2 or parts[0] not in adjs or parts[1] not in nouns:
            print("note: not an adjective + noun pair from the current lists; recording anyway",
                  file=sys.stderr)
        with used_path.open("a", encoding="utf-8") as f:
            f.write(name + "\n")
        print(f"recorded: {name.title()}")
        return

    rng = random.Random(args.seed)
    batch = []
    for _ in range(args.count):
        name = make_name(adjs, nouns, used | set(batch), args.alliterate, rng)
        if name is None:
            print("could not find enough unused names", file=sys.stderr)
            break
        batch.append(name)
    print("\n".join(n.title() for n in batch))


if __name__ == "__main__":
    main()
