# Malaysia prayer time investigation · 2026

[Reference index](../README.md) · [Study results](summary.csv) · [Coordinates](locations.csv) · [Published times](published.csv)

The main source of the differences in the 12 zones tested is the location used for the calculation. Kelantan also needs distinct handling for Isha. A national offset cannot reproduce these local rules. These tests measure agreement with published schedules. They cannot establish the observed time of sunset or determine the religious validity of any prayer.

## Method

The study tested [adhan-swift PR #106 at bf0e940](https://github.com/batoulapps/adhan-swift/tree/bf0e940e91af7ac69d5b8670e228b5dfd79c7107) against all six events on all 365 days in each sampled zone. The settings were the default Malaysia preset, Shafi Asr, zero elevation above the horizon, and UTC+8. The sample gives each zone equal weight. Each city represents a single sample location in its zone.

The source for published.csv was [JAKIM e-Solat](https://www.e-solat.gov.my/index.php?r=esolatApi/takwimsolat&period=year&zone=WLY01), queried separately for each zone in locations.csv on December 23, 2026. The comparison verified the zone, dates and minute precision. All 2,190 SGR01 times also agreed with the [Selangor Mufti’s 2026 Zone 1 PDF](https://www.muftiselangor.gov.my/wp-content/uploads/2025/10/JADUAL-WAKTU-SOLAT-ZON-1-1.pdf). The Melaka fixture agreed with all 2,190 MLK01 entries.

The reference coordinates come from the zone tables in [JUPEM’s 2025 Almanak Falak Syarie Malaysia](https://www.jupem.gov.my/storage/upload/pdf/alamanak2025.pdf#page=174). These are candidate coordinates for 2026. An equivalent complete 2026 list was unavailable. The reference model uses one point except for the following zones.

- WLY01 and WLY02 use point 1 for prayers and point 2 for sunrise. The [Federal Territories Mufti](https://muftiwp.gov.my/en/unit-falak2/149-soalan-soalan-lazim-falak/4021-) identifies separate points. The coordinates here use the almanac’s precision.
- SGR01 uses the same split as a hypothesis. The [Selangor Mufti’s FAQ, questions 23–24](https://www.muftiselangor.gov.my/wp-content/uploads/2024/07/FULL-soalan-falak-240624-1.pdf) identifies Gedangsa for the zone and describes rounding prayers up and sunrise down.
- PNG01 uses the earliest sunrise and latest prayer times among five published points as a hypothesis. The aggregation rule has not been verified for 2026.

## Results

Each comparison represents one event in one zone on one day. In every table, early and late are relative to the published clock time.

| Input | Exact | Within one minute, including exact | More than one minute apart |
| --- | ---: | ---: | ---: |
| City coordinates | 6,782 | 20,702 | 5,578 |
| Reference model | 23,108 | 25,524 | 756 |
| Reference model with 17° Isha only in Kelantan | 23,776 | 26,254 | 26 |

The reference models are experiments. Callers select the Kelantan preset explicitly. The library does not look up zones or combine coordinates.

### Maghrib

| Input | Early | Exact | Late | Mean absolute difference in minutes |
| --- | ---: | ---: | ---: | ---: |
| City | 3,195 | 1,185 | 0 | 0.98 |
| City plus 1 minute | 878 | 2,317 | 1,185 | 0.52 |
| City plus 2 minutes | 216 | 662 | 3,502 | 1.12 |
| Reference model | 276 | 3,987 | 117 | 0.09 |
| Reference model plus 1 minute | 0 | 276 | 4,104 | 0.96 |

Kuala Lumpur on March 10 and Kuching on February 25 illustrate the difference. The city estimates were 19:26 and 18:54. Using the zone points gave 19:28 and 18:57, matching both schedules. The reference model still gave Maghrib one minute early on two Ramadan dates in each zone. All Maghrib calculations at identical coordinates matched the Singapore preset.

### Sunrise

In WLY01 the city result was late on 95 days. Using the western prayer reference for sunrise made this worse at 333 days. Using the eastern sunrise point gave 354 exact matches, six early and five late. Substituting true floor rounding for the preset’s minus-one-minute then round-up behavior changes only exact-minute inputs. In the zone model this changed 77 of 4,380 sunrises, with exact matches going from 4,035 to 4,032. It does not address the location difference.

### Kelantan

[Malaysian technical guidance](https://pintu.instun.gov.my/storage/assets/file/attachment/kfd27gUjUJmLgsxJY1XYCbdfU1f8i7vV.pdf#page=8) documents 17° Isha for Kelantan. It predates the [2019 Fajr revision](https://muftiwp.gov.my/ms/artikel/al-kafi-li-al-fatawi/4271-al-kafi-1638-pasca-perubahan-waktu-subuh-adakah-waktu-syuruk-dan-imsak-berubah). The experiment held Fajr at 18° and varied Isha alone. At the two zone points, 18° put all 730 Isha times 3–5 minutes late. At 17°, 668 matched, 41 were one minute early and 21 were one minute late. In all ten other zones 17° was 4–6 minutes early. At the Kelantan city coordinates, 17° still left 189 results more than one minute away. Changing the angle alone cannot reproduce a zone schedule.

### Outstanding checks and PR implications

The 26 remaining discrepancies of two minutes are all early in WLY01 and SGR01. Both zones have identical published times for all five prayers throughout the year. They share 11 early Fajr dates between June 4 and July 6 and two early Asr dates, March 31 and September 13. The cause remains open. The other 2,478 non-exact comparisons differ by one minute.

Keep the national method coordinate-based and document the limits of agreement with e-Solat. Swift 057c9d1 implements the Kelantan choice as a preset. Both reference points were checked. The shared fixture uses Bandar Rantau Panjang in KTN01. Pos Dakoh in KTN02 provides an independent comparison. The [JAKIM zone appendix](https://www.e-solat.gov.my/portalassets/files/Lampiran%20B.pdf#page=5) also identifies these points. Confirm the current zone rules before building zone support. If exact observance of the published schedule is the product requirement, use the published schedule. [Sarawak has announced a zone change from 9 to 12 on January 1, 2027](https://ukas.sarawak.gov.my/web/subpage/news_view/55803), including the move of Kuching from zone 8 to zone 12. Any mapping needs effective dates.

## Reproduce

See [replay instructions](../Replay.md). The original times and daily comparison are saved in the offline archive under `malaysia/`.

- [locations.csv](locations.csv) lists the city and reference coordinates. Each reference is latitude north then longitude east in degrees, minutes and seconds. A vertical bar separates points.
- [summary.csv](summary.csv) separates city, first reference point and the zone model. Syuruk means sunrise. Alternate rows compare 17° Isha, Singapore Fajr and sunrise rounded down with no extra offset.
- `daily.csv` gives local times and signed differences in minutes, computed minus published. The reference column uses 18° Isha. The last column provides the alternate 17° time.
- `times.txt` contains the Swift output in minutes after midnight for the city (index 0) and reference points (indices 1 onward). The day index starts at zero. The six standard times are followed by alternate Isha, Singapore Fajr and sunrise rounded down.
