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

df = parse_logs("sample_events.log")
print(df)
print(f"\nTotal events: {len(df)}")
