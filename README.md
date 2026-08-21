# Simple SIEM Dashboard

A beginner Python project that parses login event logs, aggregates the data with 
pandas, and visualizes it with matplotlib — a simplified version of what real SIEM 
tools (Splunk, ELK, QRadar) do under the hood.

## What it does
- Parses raw log lines into a structured pandas DataFrame
- Identifies the top offending IPs by failed login count
- Aggregates login events (success/failed) per hour
- Generates two charts: top offending IPs, and events over time

## Files
- `siem_dashboard.py` — the main script
- `sample_events.log` — example log data used for testing
- `top_ips_chart.png` — generated bar chart of worst offending IPs
- `events_over_time_chart.png` — generated line chart of events per hour

## How to run it
1. Install dependencies: `pip install pandas matplotlib`
2. Run: `python siem_dashboard.py`
3. Check the terminal output and the two generated `.png` chart files

## Example output

![Top Offending IPs](top_ips_chart.png)

![Events Over Time](events_over_time_chart.png)

## What I learned
- Using pandas to parse, structure, and aggregate log data (groupby, value_counts)
- Building time-series aggregations (grouping events by hour)
- Creating and saving data visualizations with matplotlib
- The conceptual basis of how real SIEM dashboards summarize security events

## Next steps
- Add a simple web interface (e.g. Streamlit) for an interactive dashboard
- Support ingesting real log formats (syslog, Windows Event Log, Apache/Nginx)
- Add alerting thresholds (e.g. auto-flag if failed logins spike above X in an hour)
