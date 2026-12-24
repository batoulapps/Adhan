# Reproduce the December 2026 comparisons

Run `python3 replay.py` from this directory with Swift 6 and Python 3.9 or later. The script builds the studies in a temporary directory, checks all dates and compares the outputs to the saved results. It prints the key counts and exits with an error if any results change. No network requests are made.

The local archive contains a snapshot of [Swift 057c9d1](https://github.com/batoulapps/adhan-swift/tree/057c9d14f4f8e39f3440041616f033bd7ad0ecc8). From a clean Git clone, pass a checkout of that revision instead.

```sh
python3 replay.py /path/to/adhan-swift
```

The original Malaysian experiment used [bf0e940](https://github.com/batoulapps/adhan-swift/tree/bf0e940e91af7ac69d5b8670e228b5dfd79c7107) with a 17° Isha override. The replay uses the new Kelantan preset in 057c9d1 and checks that the settings and all results still agree. The Indonesian experiment compares alternative sunrise calculations using the same solar day as the preset. These cases do not modify the library.

To inspect individual days without compiling, see [Jakarta differences](Indonesia/differences.csv) and the archive’s `malaysia/daily.csv`. With the archive, you can also rerun only the Malaysia statistics in a scratch directory using `Malaysia/analyze.py`, `Malaysia/locations.csv`, `Malaysia/published.csv` and `Archive/malaysia/times.txt`.

Always verify the archive before using it. Run `shasum -a 256 -c SHA256SUMS` from this directory and use the snapshot only if it comes from a trusted copy. The checksums detect an incomplete or altered local file. They do not authenticate a publisher or establish a prayer time.
