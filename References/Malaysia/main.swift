import Foundation

func degrees(_ s: Substring) -> Double {
    let v = s.split(separator: ":").map { Double($0)! }
    return v[0] + v[1] / 60 + v[2] / 3600
}
var cal = Calendar(identifier: .gregorian)
cal.timeZone = TimeZone(identifier: "Asia/Kuala_Lumpur")!
let start = cal.date(from: DateComponents(year: 2026, month: 1, day: 1))!
let rows = try String(contentsOfFile: "locations.csv", encoding: .utf8).split(separator: "\n").dropFirst()
for row in rows {
    let f = row.split(separator: ",")
    let points =
        [(Double(f[2])!, Double(f[3])!)]
        + f[4].split(separator: "|").map {
            let pair = $0.split(separator: " ")
            return (degrees(pair[0]), degrees(pair[1]))
        }
    for (index, point) in points.enumerated() {
        let coords = Coordinates(latitude: point.0, longitude: point.1, timeZone: cal.timeZone)
        var alternate = CalculationMethod.malaysia.params
        alternate.ishaAngle = 17
        alternate.method = .malaysiaKelantan
        precondition(alternate == CalculationMethod.malaysiaKelantan.params)
        for n in 0..<365 {
            let midnight = cal.date(byAdding: .day, value: n, to: start)!
            let day = cal.dateComponents([.year, .month, .day], from: midnight)
            func times(_ p: CalculationParameters) -> PrayerTimes {
                PrayerTimes(coordinates: coords, date: day, calculationParameters: p)!
            }
            let t = times(CalculationMethod.malaysia.params)
            let other = times(CalculationMethod.malaysiaKelantan.params)
            let sg = times(CalculationMethod.singapore.params)
            precondition(t.maghrib == sg.maghrib && other.maghrib == t.maghrib)
            let values = [t.fajr, t.sunrise, t.dhuhr, t.asr, t.maghrib, t.isha, other.isha, sg.fajr]
            let minutes = values.map { Int($0.timeIntervalSince(midnight) / 60) }
            let rawSunrise = Calendar.gregorianUTC.date(from: t.solarTime.sunrise!)!
            let down = Int(rawSunrise.timeIntervalSince(midnight) / 60)
            precondition(down == minutes[1] || down == minutes[1] + 1)
            print(f[0], index, n, (minutes + [down]).map(String.init).joined(separator: " "))
        }
    }
}
