# Southeast Asian calculation methods

[Reference index](README.md) · [Sources](Sources.md) · [Malaysia evidence](Malaysia/README.md) · [Indonesia evidence](Indonesia/README.md)

These are the choices in [Adhan Swift at 057c9d1](https://github.com/batoulapps/adhan-swift/blob/057c9d14f4f8e39f3440041616f033bd7ad0ecc8/Sources/Models/CalculationMethod.swift). A preset combines an astronomical calculation, minute adjustments and rounding. It does not look up an official timetable.

## Settings

Angles are positive degrees below the horizon. Apply the signed minute adjustments before rounding up to the minute. An exact minute stays unchanged. Unlisted adjustments are zero.

| Swift method | Fajr | Isha | Maghrib basis | Adjustments in minutes |
| --- | ---: | ---: | --- | --- |
| `.singapore` | 20° | 18° | Sunset | Dhuhr +1 |
| `.malaysia` | 18° | 18° | Sunset | Sunrise −1, Dhuhr +1 |
| `.malaysiaKelantan` | 18° | 17° | Sunset | Sunrise −1, Dhuhr +1 |
| `.indonesia` | 20° | 18° | Sun 1° below the horizon in the evening | Fajr +2, sunrise −4, Dhuhr +3, Asr +2, Maghrib +2, Isha +2 |

## Why these choices

**Singapore.** Preserve the existing MUIS preset and its stored value. The previous documentation grouped Malaysia and Indonesia under Singapore. Clients using it for those countries must choose a new method explicitly. The country names follow existing cases such as Singapore and Turkey. Document the institutions alongside the names. New cases require updates to exhaustive switches.

**Malaysia.** The [2019 national decision](https://muftiwp.gov.my/ms/artikel/al-kafi-li-al-fatawi/4271-al-kafi-1638-pasca-perubahan-waktu-subuh-adakah-waktu-syuruk-dan-imsak-berubah) moved Fajr from 20° to 18°. At the same location, Malaysia keeps Singapore's Maghrib calculation. A city can produce an earlier time than the schedule for its whole zone. Across the study's 4,380 city and date combinations, adding one minute to Maghrib still left 878 early results. At the candidate zone references the same change increased the mean absolute difference from 0.09 to 0.96 minutes. Keep the current offsets. Use the official schedule when exact agreement is required.

**Kelantan.** Kelantan is a Malaysian state. The Isha rule applies to both of its prayer zones, KTN01 and KTN02. [Technical guidance, slide 8](https://pintu.instun.gov.my/storage/assets/file/attachment/kfd27gUjUJmLgsxJY1XYCbdfU1f8i7vV.pdf#page=8) records 17° for Isha. Its older Fajr information predates the national revision. Keep Fajr at 18°. Across both reference points in 2026, the 18° Isha calculation was 3–5 minutes late on all 730 comparisons. At 17°, 668 matched, 41 were one minute early and 21 one minute late. Only KTN01 is a shared regression fixture. KTN02 provides a second check.

The application selects the method. Prefer a reliable state identifier such as [MY-03](https://assets.publishing.service.gov.uk/media/6aeb197c0641e871642b80e9/Malaysia_Toponymic_Factfile.pdf#page=3) and allow manual selection. In a December 2026 Apple reverse-geocoding check at Kota Bharu and Jeli, the administrative area was “Kelantan” in English and Malay and “Negeri Kelantan” with an Arabic locale. The country code stayed MY. Kota Bharu alone would miss other cities. [Apple](https://developer.apple.com/documentation/corelocation/clplacemark/administrativearea) allows abbreviated or missing state names, and [Google](https://developers.google.com/maps/documentation/geocoding/guides-v3/requests-geocoding) does not guarantee ISO subdivision codes. Adhan does no geocoding.

**Indonesia.** Apply the Kemenag margin, then account for the library's current rounding and solar geometry. The extra minute at Dhuhr is an empirical timetable adjustment. The sunrise offset is an approximation. The [Jakarta comparison](Indonesia/README.md) explains both. A Maghrib angle is independent of a minute offset. Use the angle crossing only if it follows sunset and precedes Isha, with sunset as the fallback.

## Implementation and follow-up

| Shared method | Swift | JavaScript proposal | Kotlin proposal | 2026 fixture |
| --- | --- | --- | --- | --- |
| Malaysia | `.malaysia` | `Malaysia()` | `MALAYSIA` | Melaka-JAKIM.json |
| MalaysiaKelantan | `.malaysiaKelantan` | `MalaysiaKelantan()` | `MALAYSIA_KELANTAN` | Kelantan-JAKIM.json |
| Indonesia | `.indonesia` | `Indonesia()` | `INDONESIA` | Jakarta-Indonesia.json |

- [Swift #100](https://github.com/batoulapps/adhan-swift/pull/100) contributed the initial Malaysia and Indonesia implementation and timetables. [Swift #106](https://github.com/batoulapps/adhan-swift/pull/106) preserves that contribution and adds Kelantan. The local Swift suite passed 141 tests at 057c9d1.
- [Test data #2](https://github.com/batoulapps/adhan-testdata/pull/2) has the same three fixture files. Swift uses a subtree at `Tests/Resources`. After the shared PR lands, record the new subtree revision and compare the trees again. The saved PR branch predates unrelated corrections on shared master.
- [JavaScript #263](https://github.com/batoulapps/adhan-js/issues/263) and [Kotlin #103](https://github.com/batoulapps/adhan-kotlin/issues/103) track the new methods. Both test suites load every shared file. Map the three names before syncing. Kotlin must revisit [#60](https://github.com/batoulapps/adhan-kotlin/issues/60) to implement angle-based Maghrib.
- [Swift #118](https://github.com/batoulapps/adhan-swift/issues/118) proposes per-prayer rounding and a configurable sunrise angle. Decide how the angle interacts with observer height and test other Indonesian cities before changing the preset.
- Zone selection remains separate. Some Malaysian zones use different points for sunrise. Zone definitions change over time. [Sarawak announced](https://ukas.sarawak.gov.my/web/subpage/news_view/55803) a move from nine to twelve zones on 1 January 2027, including Kuching moving from zone 8 to zone 12. Do not apply 2026 identifiers indefinitely.
