import datetime

LOG_FILE = "../logs/log.txt"

def parse_logs():
    logs = []

    with open(LOG_FILE, "r") as file:
        for line in file:
            parts = line.strip().split(" | ")
            if len(parts) != 4:
                continue

            username, ip, country, time = parts

            logs.append({
                "username": username,
                "ip": ip,
                "country": country,
                "time": datetime.datetime.strptime(time, "%Y-%m-%d %H:%M:%S")
            })

    return logs


def detect_suspicious(logs):
    user_activity = {}

    for log in logs:
        user = log["username"]

        if user not in user_activity:
            user_activity[user] = []

        user_activity[user].append(log)

    # Check each user
    for user, activities in user_activity.items():
        activities.sort(key=lambda x: x["time"])

        for i in range(len(activities) - 1):
            current = activities[i]
            next_log = activities[i + 1]

            time_diff = (next_log["time"] - current["time"]).seconds / 60

            # 🚨 Rule: Different country within 5 minutes
            if current["country"] != next_log["country"] and time_diff <= 5:
                print(f"⚠️ Suspicious login detected for {user}!")
                print(f"{current['country']} → {next_log['country']} within {time_diff} minutes\n")

        # 🚨 Rule: Too many logins
        if len(activities) > 5:
            print(f"⚠️ Too many login attempts for {user} ({len(activities)} times)\n")


if __name__ == "__main__":
    logs = parse_logs()
    detect_suspicious(logs)