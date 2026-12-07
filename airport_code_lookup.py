#!/usr/bin/env python3
"""Airport Code Lookup - find IATA codes, cities and countries for airports.

Offline sample data: 36 major airports. Search by IATA code, city or
country, or list them all.
"""
import argparse

AIRPORTS = [
    ("DEL", "Indira Gandhi International", "New Delhi", "India"),
    ("BOM", "Chhatrapati Shivaji Maharaj International", "Mumbai", "India"),
    ("BLR", "Kempegowda International", "Bengaluru", "India"),
    ("MAA", "Chennai International", "Chennai", "India"),
    ("LHR", "Heathrow", "London", "United Kingdom"),
    ("CDG", "Charles de Gaulle", "Paris", "France"),
    ("JFK", "John F. Kennedy International", "New York", "United States"),
    ("LAX", "Los Angeles International", "Los Angeles", "United States"),
    ("SFO", "San Francisco International", "San Francisco", "United States"),
    ("ORD", "O'Hare International", "Chicago", "United States"),
    ("YYZ", "Toronto Pearson International", "Toronto", "Canada"),
    ("HND", "Haneda", "Tokyo", "Japan"),
    ("NRT", "Narita International", "Tokyo", "Japan"),
    ("SIN", "Changi", "Singapore", "Singapore"),
    ("BKK", "Suvarnabhumi", "Bangkok", "Thailand"),
    ("DXB", "Dubai International", "Dubai", "UAE"),
    ("DOH", "Hamad International", "Doha", "Qatar"),
    ("IST", "Istanbul Airport", "Istanbul", "Turkiye"),
    ("FRA", "Frankfurt am Main", "Frankfurt", "Germany"),
    ("AMS", "Amsterdam Schiphol", "Amsterdam", "Netherlands"),
    ("MAD", "Adolfo Suarez Madrid-Barajas", "Madrid", "Spain"),
    ("FCO", "Leonardo da Vinci-Fiumicino", "Rome", "Italy"),
    ("SYD", "Kingsford Smith", "Sydney", "Australia"),
    ("MEL", "Melbourne Airport", "Melbourne", "Australia"),
    ("AKL", "Auckland Airport", "Auckland", "New Zealand"),
    ("GRU", "Sao Paulo/Guarulhos", "Sao Paulo", "Brazil"),
    ("EZE", "Ministro Pistarini International", "Buenos Aires", "Argentina"),
    ("CAI", "Cairo International", "Cairo", "Egypt"),
    ("JNB", "O. R. Tambo International", "Johannesburg", "South Africa"),
    ("ICN", "Incheon International", "Seoul", "South Korea"),
    ("PEK", "Beijing Capital International", "Beijing", "China"),
    ("HKG", "Hong Kong International", "Hong Kong", "China"),
    ("KUL", "Kuala Lumpur International", "Kuala Lumpur", "Malaysia"),
    ("CGK", "Soekarno-Hatta International", "Jakarta", "Indonesia"),
    ("ZRH", "Zurich Airport", "Zurich", "Switzerland"),
    ("VIE", "Vienna International", "Vienna", "Austria"),
]
BY_CODE = {a[0]: a for a in AIRPORTS}

def show(row):
    code, name, city, country = row
    print(f"{code}  |  {name}  |  {city}, {country}")

def main():
    p = argparse.ArgumentParser(description="Airport Code Lookup (IATA)")
    p.add_argument("--code", help="Look up one IATA code, e.g. DEL")
    p.add_argument("--city", help="Search airports by city name")
    p.add_argument("--country", help="Search airports by country")
    p.add_argument("--list", action="store_true", help="List all airports in the database")
    args = p.parse_args()
    if args.code:
        row = BY_CODE.get(args.code.strip().upper())
        if row:
            show(row)
        else:
            print(f"No airport found for code {args.code.upper()!r}. Try --list.")
        return
    if args.city:
        hits = [a for a in AIRPORTS if args.city.lower() in a[2].lower()]
        print(f"{len(hits)} airport(s) in cities matching {args.city!r}:")
        for row in hits:
            show(row)
        return
    if args.country:
        hits = [a for a in AIRPORTS if args.country.lower() in a[3].lower()]
        print(f"{len(hits)} airport(s) in {args.country.title()}:")
        for row in hits:
            show(row)
        return
    if args.list:
        print(f"{len(AIRPORTS)} airports in the database:")
        for row in sorted(AIRPORTS):
            show(row)
        return
    # Demo mode.
    print("Airport Code Lookup - demo")
    for code in ("DEL", "LHR", "SIN", "JFK"):
        show(BY_CODE[code])
    print("\nTry: python3 airport_code_lookup.py --code DEL")
    print("     python3 airport_code_lookup.py --country India")

if __name__ == "__main__":
    main()
