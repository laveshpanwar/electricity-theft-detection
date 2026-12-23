import csv

rows_html = ""

with open('../data/power_data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        day = row['day']
        sent = int(row['transformer_sent'])
        
        meters = {
            'meter_1': int(row['meter_1']),
            'meter_2': int(row['meter_2']),
            'meter_3': int(row['meter_3']),
            'meter_4': int(row['meter_4']),
            'meter_5': int(row['meter_5']),
            'meter_6': int(row['meter_6']),
        }
        
        used = sum(meters.values())
        missing = sent - used
        
        status = "Normal"
        row_style = "background-color: #e8f5e9;"
        alert_text = "None"
        
        if missing > 0:
            flagged = []
            for name, reading in meters.items():
                if reading < 200:
                    flagged.append(f"{name} ({reading} units)")
            if flagged:
                status = "Theft Alert"
                row_style = "background-color: #ffebee; color: #b71c1c; font-weight: bold;"
                alert_text = "Check " + ", ".join(flagged)
        
        print(f"{day}: Sent = {sent}, Meters Total = {used}, Missing = {missing} -> {status}")
        
        rows_html += f"""
        <tr style="{row_style}">
            <td>{day}</td>
            <td>{sent}</td>
            <td>{used}</td>
            <td>{missing}</td>
            <td>{status}</td>
            <td>{alert_text}</td>
        </tr>
        """

html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Electricity Theft Detection Dashboard</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f4f6f8; }}
        h1 {{ color: #1a237e; }}
        table {{ border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: center; }}
        th {{ background-color: #1a237e; color: white; }}
    </style>
</head>
<body>
    <h1>Smart Grid Electricity Theft Detection Dashboard</h1>
    <p>Daily summary comparing transformer output against individual meter readings.</p>
    <table>
        <tr>
            <th>Day</th>
            <th>Transformer Sent</th>
            <th>Meters Total</th>
            <th>Missing Units</th>
            <th>Status</th>
            <th>Suspected Meter</th>
        </tr>
        {rows_html}
    </table>
</body>
</html>
"""

with open('../dashboard.html', 'w') as out_file:
    out_file.write(html_content)

print("\nDashboard saved to: electricity_theft_project/dashboard.html")