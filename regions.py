
REGIONS = {
    "Andhra Pradesh": [
        "Vijayawada",
        "Guntur",
        "Visakhapatnam",
        "Kurnool"
    ],
    "Telangana": [
        "Hyderabad",
        "Warangal",
        "Nizamabad",
        "Karimnagar"
    ],
    "Tamil Nadu": [
        "Chennai",
        "Coimbatore",
        "Madurai",
        "Thanjavur"
    ],
    "Kerala": [
        "Kochi",
        "Thrissur",
        "Kozhikode",
        "Palakkad"
    ],
    "Karnataka": [
        "Bengaluru",
        "Mysuru",
        "Hubballi",
        "Belagavi"
    ]
}

if __name__ == "__main__":
    for state, cities in REGIONS.items():
        print(f"\n{state}")
        for city in cities:
            print(f" - {city}")
