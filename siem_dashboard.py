import pandas as pd
import matplotlib.pyplot as plt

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

def plot_top_ips(ip_counts, output_file="top_ips_chart.png"):
    plt.figure(figsize=(8, 5))
    ip_counts.plot(kind="bar", color="crimson")
    plt.title("Top Offending IPs (Failed Logins)")
    plt.xlabel("IP Address")
    plt.ylabel("Failed Login Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_file)
    print(f"Chart saved to {output_file}")

def plot_events_over_time(hourly_data, output_file="events_over_time_chart.png"):
    plt.figure(figsize=(8, 5))
    hourly_data.plot(kind="line", marker="o")
    plt.title("Login Events Per Hour")
    plt.xlabel("Hour")
    plt.ylabel("Event Count")
    plt.legend(title="Status")
    plt.tight_layout()
    plt.savefig(output_file)
    print(f"Chart saved to {output_file}")

df = parse_logs("sample_events.log")

ip_counts = top_offending_ips(df)
hourly = events_per_hour(df)

print("=== Top Offending IPs ===")
print(ip_counts)
print("\n=== Events Per Hour ===")
print(hourly)

plot_top_ips(ip_counts)
plot_events_over_time(hourly)
