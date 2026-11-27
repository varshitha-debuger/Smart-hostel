# Smart-hostel

Smart Hostel Resource Monitoring
1. Problem Statement
Hostels consume electricity and water across multiple rooms and floors.
Monitoring these resources helps identify unusually high consumption,
calculate room-wise charges, detect threshold violations, and compare
resource utilization between floors. This program analyses room-wise
electricity and water readings for a billing period and produces a report.

2. Objectives
Record electricity and water consumption for each hostel room.
Validate room numbers, floor numbers, and consumption readings.
Calculate electricity and water charges separately and together.
Detect rooms that exceed the permitted consumption thresholds.
Aggregate consumption and charges floor by floor.
Compare floor-wise resource utilization and identify the highest-consuming
floor for each resource.
3. Assumptions
The program analyses one billing period.
Electricity is measured in kilowatt-hours (kWh).
Water is measured in kilolitres (kL).
Electricity rate is 8 currency units per kWh.
Water rate is 25 currency units per kL.
The per-room thresholds are 150 kWh for electricity and 20 kL for water.
Consumption values are non-negative numbers.
Each room number is unique and belongs to one positive floor number.
The sample rates and thresholds are illustrative. They can be changed at
the top of main.py to match the hostel's actual rules.
No fixed charges, taxes, or penalties are included.
4. Formulas
Electricity charge

Electricity Charge = Electricity Consumption * Electricity Rate
Water charge

Water Charge = Water Consumption * Water Rate
Total room charge

Total Charge = Electricity Charge + Water Charge
Room threshold utilization

Utilization Percentage = (Room Consumption / Room Threshold) * 100
A room violates a threshold when its consumption is strictly greater than
the applicable limit. Consumption equal to the limit is not a violation.

Floor utilization

Floor Utilization = (Total Floor Consumption / Sum of Room Limits on Floor) * 100
The floor comparison uses the combined limits of all rooms on that floor.
It is therefore comparable across floors even if floors have different
numbers of rooms.

5. Algorithm
Start the program.
Read room number, floor, electricity, and water readings.
Validate that room numbers are unique and floor numbers are positive.
Check that consumption readings are numeric and non-negative.
If errors exist, display them and stop.
For each room, calculate electricity charges.
Calculate water charges and total charges.
Compare consumption with the per-room thresholds.
Record any electricity or water threshold violations.
Group room results by floor.
Calculate floor-wise electricity and water totals.
Calculate floor-wise charges and utilization percentages.
Identify the floor with the highest electricity and water consumption.
Display room-wise and floor-wise reports.
Stop.
6. Flowchart
7. Pseudocode
START
    READ room records
    VALIDATE unique room numbers
    VALIDATE positive floor numbers
    VALIDATE non-negative consumption values

    IF validation errors exist THEN
        DISPLAY errors
        STOP
    END IF

    FOR each room
        electricity_charge = electricity * electricity_rate
        water_charge = water * water_rate
        total_charge = electricity_charge + water_charge

        IF electricity > electricity_limit THEN
            RECORD electricity violation
        END IF

        IF water > water_limit THEN
            RECORD water violation
        END IF

        CALCULATE room utilization percentages
        GROUP room results by floor
    END FOR

    FOR each floor
        ADD electricity and water consumption
        ADD room charges
        CALCULATE combined threshold limits
        CALCULATE floor utilization percentages
    END FOR

    IDENTIFY floor with highest electricity consumption
    IDENTIFY floor with highest water consumption

    DISPLAY room-wise charges and violations
    DISPLAY floor-wise comparison
STOP
8. Python Source Code
The complete program is available in main.py.

It uses basic Python concepts: lists, dictionaries, loops, conditional
statements, functions, arithmetic operations, and comparisons.

9. How to Run
Install Python 3.

Download or clone this project.

Open a terminal in the project folder.

Run:

python main.py
To analyse your hostel's readings, edit the rooms list and the rate and
threshold constants at the top of main.py.

Each room record contains:

room: unique room number
floor: floor number
electricity: electricity consumption in kWh
water: water consumption in kL
10. Sample Test Cases
Test	Input condition	Expected result
1	Consumption below both limits	Charges calculated; no violation
2	Electricity equals 150 kWh	No electricity violation
3	Electricity is above 150 kWh	Electricity violation reported
4	Water equals 20 kL	No water violation
5	Water is above 20 kL	Water violation reported
6	Both readings exceed limits	Both violations reported
7	Negative consumption	Validation error
8	Duplicate room number	Validation error
9	Invalid or zero floor number	Validation error
10	Multiple rooms on one floor	Floor totals and utilization are aggregated
11. Sample Output
With the sample data supplied in main.py, the output is:

SMART HOSTEL RESOURCE MONITORING
========================================================================
Rates: electricity = 8.00 per kWh; water = 25.00 per kL
Limits per room: electricity = 150.0 kWh; water = 20.0 kL

ROOM-WISE REPORT
------------------------------------------------------------------------
Room 101 (Floor 1) | Electricity: 120.0 kWh | Water: 15.0 kL
  Charges: Electricity = 960.00, Water = 375.00, Total = 1335.00
  Threshold use: Electricity = 80.0%, Water = 75.0%
  Threshold violations: None
Room 102 (Floor 1) | Electricity: 175.0 kWh | Water: 18.0 kL
  Charges: Electricity = 1400.00, Water = 450.00, Total = 1850.00
  Threshold use: Electricity = 116.7%, Water = 90.0%
  Threshold violations: Electricity
Room 103 (Floor 1) | Electricity: 140.0 kWh | Water: 22.0 kL
  Charges: Electricity = 1120.00, Water = 550.00, Total = 1670.00
  Threshold use: Electricity = 93.3%, Water = 110.0%
  Threshold violations: Water
Room 201 (Floor 2) | Electricity: 160.0 kWh | Water: 19.0 kL
  Charges: Electricity = 1280.00, Water = 475.00, Total = 1755.00
  Threshold use: Electricity = 106.7%, Water = 95.0%
  Threshold violations: Electricity
Room 202 (Floor 2) | Electricity: 130.0 kWh | Water: 24.0 kL
  Charges: Electricity = 1040.00, Water = 600.00, Total = 1640.00
  Threshold use: Electricity = 86.7%, Water = 120.0%
  Threshold violations: Water
Room 203 (Floor 2) | Electricity: 145.0 kWh | Water: 16.0 kL
  Charges: Electricity = 1160.00, Water = 400.00, Total = 1560.00
  Threshold use: Electricity = 96.7%, Water = 80.0%
  Threshold violations: None
Room 301 (Floor 3) | Electricity: 190.0 kWh | Water: 25.0 kL
  Charges: Electricity = 1520.00, Water = 625.00, Total = 2145.00
  Threshold use: Electricity = 126.7%, Water = 125.0%
  Threshold violations: Electricity, Water
Room 302 (Floor 3) | Electricity: 155.0 kWh | Water: 21.0 kL
  Charges: Electricity = 1240.00, Water = 525.00, Total = 1765.00
  Threshold use: Electricity = 103.3%, Water = 105.0%
  Threshold violations: Electricity, Water
Room 303 (Floor 3) | Electricity: 135.0 kWh | Water: 17.0 kL
  Charges: Electricity = 1080.00, Water = 425.00, Total = 1505.00
  Threshold use: Electricity = 90.0%, Water = 85.0%
  Threshold violations: None

FLOOR-WISE RESOURCE COMPARISON
------------------------------------------------------------------------
Floor 1 (3 rooms)
  Electricity: 435.0 kWh (96.7% of combined room limits)
  Water: 55.0 kL (91.7% of combined room limits)
  Total charges: 4855.00
  Rooms with at least one violation: 2
Floor 2 (3 rooms)
  Electricity: 435.0 kWh (96.7% of combined room limits)
  Water: 59.0 kL (98.3% of combined room limits)
  Total charges: 4955.00
  Rooms with at least one violation: 2
Floor 3 (3 rooms)
  Electricity: 480.0 kWh (106.7% of combined room limits)
  Water: 63.0 kL (105.0% of combined room limits)
  Total charges: 5415.00
  Rooms with at least one violation: 2

HIGHLIGHTS
Highest electricity consumption: Floor 3
Highest water consumption: Floor 3
12. Conclusion
The program successfully monitors room-wise electricity and water consumption,
calculates resource charges, detects threshold violations, and compares
resource utilization across hostel floors. In the sample dataset, Floor 3
has the highest electricity and water consumption. This report can help
hostel management identify high-consumption rooms and improve resource
management.

