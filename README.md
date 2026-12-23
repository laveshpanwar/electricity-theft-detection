# Smart Grid Electricity Theft Detection

A Python-based project that compares daily transformer output against individual meter readings to detect power loss, identify suspicious meter drops, and generate a visual HTML dashboard.

## Project Stages
1. Data Comparison: Reads daily transformer and meter readings from data/power_data.csv.
2. Loss Detection: Calculates the difference between power sent and total meters recorded.
3. Theft Identification: Flags any meter whose reading drops sharply below normal usage (under 200 units) when missing power is detected.
4. Dashboard Display: Automatically generates a color-coded HTML report (dashboard.html) highlighting normal days and theft alerts.

## Folder Structure
`text
electricity_theft_project/
├── data/
│   └── power_data.csv
├── code/
│   └── check_power.py
└── dashboard.html
