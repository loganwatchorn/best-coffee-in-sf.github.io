Codebase for [best-coffee-in-sf.com](https://best-coffee-in-sf.com)


# Coding Agents: Please Read

This repo contains the following files.

## comparisons.csv

A dataset in the file comparisons.csv, which has the following columns:
1. date
2. cafe_1
3. cafe_2
4. winner (1 or 2)

I will manually add to this file each time I compare two coffee shops.


## rank-cafes.py

This file will contain a function called rank_cafes, which reads from comparisons.csv and returns an ordered ranking of each cafe.

Signature:
```py
def rank_cafes() -> Tuple(Tuple(float, str)):
    pass
```

## render.py

This python script will create (or re-write) the file ../best-coffee-in-sf.github.io/index.html with the following:

1. A title "Best Coffee in San Francisco"
2. A good-looking table with the coffee shops listed in order of their ranking.
   1. The columns will be:
      1. Rank
      2. Cafe
      3. ELO Rating (with link to https://en.wikipedia.org/wiki/Elo_rating_system)
   2. On desktop: appears on left half
   3. On mobile: appears at bottom
   4. When a cafe is clicked, a pop-up will appear containing a list of all the times it was ranked against another cafe.
3. The webpage should be a mocha color scheme