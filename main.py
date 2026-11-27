
"""
Smart Hostel Resource Monitoring
--------------------------------
Analyses room-wise electricity and water consumption, calculates charges,
detects threshold violations, and compares resource use across floors.
"""

# Sample readings for one billing period.
# Electricity is measured in kWh and water in kilolitres (kL).
# Thresholds are per room for the same billing period.
ELECTRICITY_RATE = 8.0       # currency units per kWh
WATER_RATE = 25.0            # currency units per kL
ELECTRICITY_LIMIT = 150.0    # kWh per room
WATER_LIMIT = 20.0           # kL per room

rooms = [
    {"room": "101", "floor": 1, "electricity": 120, "water": 15},
    {"room": "102", "floor": 1, "electricity": 175, "water": 18},
    {"room": "103", "floor": 1, "electricity": 140, "water": 22},
    {"room": "201", "floor": 2, "electricity": 160, "water": 19},
    {"room": "202", "floor": 2, "electricity": 130, "water": 24},
    {"room": "203", "floor": 2, "electricity": 145, "water": 16},
    {"room": "301", "floor": 3, "electricity": 190, "water": 25},
    {"room": "302", "floor": 3, "electricity": 155, "water": 21},
    {"room": "303", "floor": 3, "electricity": 135, "water": 17},
]


def validate_data(room_records):
    """Validate room identifiers, floor numbers, and consumption values."""
    errors = []
    seen_rooms = set()

    if not room_records:
        errors.append("No room records were provided.")
        return errors

    for record in room_records:
        room = record.get("room")
        floor = record.get("floor")
        electricity = record.get("electricity")
        water = record.get("water")

        if not room:
            errors.append("A room record has no room number.")
        elif room in seen_rooms:
            errors.append("Duplicate room number: " + str(room))
        else:
            seen_rooms.add(room)

        if not isinstance(floor, int) or floor < 1:
            errors.append("Invalid floor number for room " + str(room))

        if not isinstance(electricity, (int, float)) or electricity < 0:
            errors.append("Invalid electricity reading for room " + str(room))

        if not isinstance(water, (int, float)) or water < 0:
            errors.append("Invalid water reading for room " + str(room))

    return errors


def analyse_rooms(room_records):
    """Calculate room charges and identify consumption limit violations."""
    results = []

    for record in room_records:
        electricity = record["electricity"]
        water = record["water"]

        electricity_charge = electricity * ELECTRICITY_RATE
        water_charge = water * WATER_RATE
        total_charge = electricity_charge + water_charge

        violations = []
        if electricity > ELECTRICITY_LIMIT:
            violations.append("Electricity")
        if water > WATER_LIMIT:
            violations.append("Water")

        electricity_utilization = (electricity / ELECTRICITY_LIMIT) * 100
        water_utilization = (water / WATER_LIMIT) * 100

        results.append({
            "room": record["room"],
            "floor": record["floor"],
            "electricity": electricity,
            "water": water,
            "electricity_charge": electricity_charge,
            "water_charge": water_charge,
            "total_charge": total_charge,
            "electricity_utilization": electricity_utilization,
            "water_utilization": water_utilization,
            "violations": violations
        })

