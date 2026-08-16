from datetime import datetime
import os

log_file = input("Enter the log file name: ")

if not os.path.exists(log_file):
    print("Error: The log file does not exist.")
    exit()

failed_attempts = 0
ip_attempts = {}
security_alerts = []

print("=== Failed Login Attempts ===")

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            failed_attempts += 1

            parts = line.split()
            username = parts[8]
            ip_address = parts[10]

            if ip_address in ip_attempts:
                ip_attempts[ip_address] += 1
            else:
                ip_attempts[ip_address] = 1

            print("Username:", username)
            print("Source IP:", ip_address)
            print("--------------------")

        elif "authentication failure" in line:
            failed_attempts += 1
            print("Sudo authentication failure detected")
            print("--------------------")

print("\n=== Analysis Summary ===")
print("Total failed attempts:", failed_attempts)

print("\n=== Attempts by IP Address ===")

for ip, count in ip_attempts.items():
    print(ip, ":", count)

    if count >= 3:
        severity = "HIGH" if count >= 5 else "MEDIUM"
        detection_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        alert_message = (
            detection_time
            + " | Severity: "
            + severity
            + " | Possible brute-force attack from "
            + ip
            + " | Attempts: "
            + str(count)
        )

        security_alerts.append(alert_message)
        print("ALERT:", alert_message)

with open("security_alerts.txt", "w") as alert_file:
    for alert in security_alerts:
        alert_file.write(alert + "\n")

print("\nSecurity alerts saved to security_alerts.txt")
