# Jakarta · 2026

[Reference index](../README.md) · [Signed daily differences](differences.csv) · [Replay instructions](../Replay.md)

The test uses the [Kota Jakarta fixture](https://github.com/batoulapps/adhan-testdata/blob/9d68d1ae5b7f57a2648fb631801146b8a60c40c7/Times/Jakarta-Indonesia.json) for 365 dates, coordinates −6.1751°, 106.8272°, Asia/Jakarta, Shafi Asr and zero elevation above the horizon. The fixture records one monthly POST to `https://bimasislam.kemenag.go.id/ajax/getShalatbln` for each month, with `provinsi=DKI Jakarta` and `kabko=Kota Jakarta`. The contributor mapped subuh, terbit, dzuhur, ashar, maghrib and isya to the six library events. The original monthly responses were unavailable. All 180 comparable entries from the [DKI Jakarta Ramadan schedule](https://dki.kemenag.go.id/storage/files/Jadwal%20Imsakiyah%202026%20%281%29.pdf) matched the fixture using [19 February 2026](https://bimasislam.kemenag.go.id/en/artikel/pemerintah-tetapkan-1-ramadan-1447-h-jatuh-pada-kamis-19-februari-2026) as day one. All 30 calculated Ramadan Maghrib times matched.

## Published guidance and approximations

[Kemenag’s handbook](https://simbi.kemenag.go.id/eliterasi/storage/perpustakaan/slims/repository/03f85417caf65e123a2d5f552fdd0102.pdf#page=92), printed pp. 82–91, describes solar altitude, rounding and the safety margin. It drops seconds at sunrise and subtracts two minutes. It rounds the prayers up and adds two minutes. Solar altitude at sunrise and sunset includes horizon dip. The study tests a fixed 1° angle as an approximation. The handbook accounts for local conditions. [Kemenag’s December 2025 explanation](https://simbi.kemenag.go.id/artikel/kemenag-jelaskan-fakta-ilmiah-dan-fikih-di-balik-penetapan-waktu-subuh-indonesia) supports the 20° Fajr criterion.

The Swift preset rounds every time up. Its −4 minute sunrise adjustment combines the −2 minute margin, −1 minute to approximate rounding down, and −1 minute to approximate the angle difference. Subtracting one minute from a rounded-up time only mimics flooring when the input has nonzero seconds. The extra Dhuhr minute brings the total to +3 and was chosen to match Jakarta. The Maghrib calculation uses a 1° depression with a separate +2 minute margin.

## Results

Each row counts days. Differences in the CSV are computed minus published, in whole minutes. All nonzero differences in these tests were one minute.

| Event | Early | Exact | Late |
| --- | ---: | ---: | ---: |
| Fajr | 0 | 357 | 8 |
| Sunrise | 94 | 271 | 0 |
| Dhuhr | 1 | 359 | 5 |
| Asr | 17 | 314 | 34 |
| Maghrib | 1 | 360 | 4 |
| Isha | 1 | 357 | 7 |

| Sunrise experiment | Early | Exact | Late |
| --- | ---: | ---: | ---: |
| Preset, 50′, round up, −4 | 94 | 271 | 0 |
| 50′, round down, −3 | 93 | 272 | 0 |
| 50′, round down, −2 | 0 | 93 | 272 |
| 1°, round down, −2 | 1 | 353 | 11 |

The last variant gained 82 exact matches but introduced 11 late sunrises, including 31 January (05:52 versus 05:51). Keep the two ideas in [Swift #118](https://github.com/batoulapps/adhan-swift/issues/118) separate from a decision to adopt that combination. One city's schedule cannot resolve the effects of local elevation or the appropriate setting nationwide.
