import pandas as pd

def parse_logs(filename):
    records = []
    with open(filename, 'r') as f:
        for line in f:
            parts = line.strip().split(' ', 2)
            date_str = parts[0]
            time_str = parts[1]
            rest = parts[2]
            
            status = "SUCCESS" if "SUCCESS" in rest else "FAILED"
            user = rest.split("user=")[1].split(" ")[0]
            ip = rest.split("ip=")[1].split(" ")[0]
            
            records.append({
                "datetime": f"{date_str} {time_str}",
                "status": status,
                "user": user,
                "ip": ip
            })
    
    df = pd.DataFrame(records)
    df["datetime"] = pd.to_datetime(df["datetime"])
    return df

def top_offending_ips(df, top_n=5):
    failed = df[df["status"] == "FAILED"]
    return failed["ip"].value_counts().head(top_n)

def events_per_hour(df):
    df["hour"] = df["datetime"].dt.floor("h")
    return df.groupby(["hour", "status"]).size().unstack(fill_value=0)

df = parse_logs("sample_events.log")

print("=== Top Offending IPs (failed logins) ===")
print(top_offending_ips(df))

print("\n=== Events Per Hour ===")
print(events_per_hour(df))
