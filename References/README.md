# Prayer time calculation references

This collection records how Adhan chose the Malaysia, Kelantan and Indonesia settings and what the tests establish. It covers the proposals in [Swift #106](https://github.com/batoulapps/adhan-swift/pull/106) and [shared data #2](https://github.com/batoulapps/adhan-testdata/pull/2) as captured on 24 December 2026. Both were open at capture. Check each library before relying on a preset in a released version.

- [Decisions and cross-platform work](Decisions.md) explains the settings, migration and remaining questions.
- [Malaysia study](Malaysia/README.md) compares 12 zones, including separate sunrise reference points and both Kelantan zones.
- [Indonesia study](Indonesia/README.md) records the Jakarta timetable and the sunrise rounding experiment.
- [Source catalogue](Sources.md) lists original URLs, publication details and paths to saved copies. [Checksums](SHA256SUMS) identify the exact source files.
- [Repeat the studies](Replay.md) explains how to reproduce the numbers with or without internet access.

## Using the offline collection

The full local collection has an `Archive/` directory alongside this guide. Open `Archive/INDEX.md` for direct links. The archive includes the supplied book, government publications, dated schedules, code snapshots and the related GitHub discussions. Full copies are kept outside the public Git history. The Adhan license covers the project's own work. Each external source retains its own terms.

A Git clone contains the source catalogue, decision record, study inputs and analysis results. To restore the offline files, copy the matching `Archive/` from the private backup into this directory. Verify it here with `shasum -a 256 -c SHA256SUMS`. Keep a backup of that directory when moving or cleaning a checkout. A missing file and a changed file both require investigation.

## Maintaining the record

Keep older results when a timetable changes. Record the zone, coordinates, source year, access date, time zone, exact implementation commit and any non-default parameters for each new comparison. Preserve the signed differences. An absolute tolerance can hide an early Maghrib or a late sunrise. Label empirical adjustments and experiments separately from an authority’s published rules. Update the catalogue and checksums when adding a snapshot.
