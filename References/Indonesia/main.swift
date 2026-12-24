import Foundation

// Compare the preset with candidate sunrise rules at the Jakarta fixture coordinates.
struct Timetable: Decodable {
    struct Parameters: Decodable {
        let latitude: Double
        let longitude: Double
        let timezone: String
    }
    let params: Parameters
    let times: [[String: String]]
}

let file = URL(fileURLWithPath: CommandLine.arguments[1])
let input = try JSONDecoder().decode(Timetable.self, from: Data(contentsOf: file))
var calendar = Calendar(identifier: .gregorian)
calendar.timeZone = TimeZone(identifier: input.params.timezone)!
let coordinates = Coordinates(
    latitude: input.params.latitude, longitude: input.params.longitude,
    timeZone: calendar.timeZone)
let start = calendar.date(from: DateComponents(year: 2026, month: 1, day: 1))!
let formatter = DateFormatter()
formatter.locale = Locale(identifier: "en_US_POSIX")
formatter.timeZone = calendar.timeZone
formatter.dateFormat = "yyyy-MM-dd h:mm a"
let names = ["fajr", "sunrise", "dhuhr", "asr", "maghrib", "isha"]
precondition(input.times.count == 365)
print(
    (["date"] + names + ["floor_minus3", "floor_minus2", "one_degree_floor_minus2"]).joined(separator: ","))
for (i, row) in input.times.enumerated() {
    let midnight = calendar.date(byAdding: .day, value: i, to: start)!
    let day = calendar.dateComponents([.year, .month, .day], from: midnight)
    let actual = PrayerTimes(
        coordinates: coordinates, date: day, calculationParameters: CalculationMethod.indonesia.params)!
    let date = row["date"]!
    let reference = names.map { name -> Date in
        let time = formatter.date(from: date + " " + row[name]!)!
        precondition(calendar.startOfDay(for: time) == midnight)
        return time
    }
    let times = [actual.fajr, actual.sunrise, actual.dhuhr, actual.asr, actual.maghrib, actual.isha]
    var differences = zip(times, reference).map { Int($0.0.timeIntervalSince($0.1) / 60) }
    func sunriseDifference(_ raw: DateComponents, minus minutes: Int) -> Int {
        let rise = Calendar.gregorianUTC.date(from: raw)!
        return Int(floor(rise.timeIntervalSince(reference[1]) / 60)) - minutes
    }
    let standard = actual.solarTime.sunrise!
    let oneDegree = actual.solarTime.timeForSolarAngle(Angle(-1), afterTransit: false)!
    differences += [
        sunriseDifference(standard, minus: 3), sunriseDifference(standard, minus: 2),
        sunriseDifference(oneDegree, minus: 2),
    ]
    print(([date] + differences.map(String.init)).joined(separator: ","))
}
