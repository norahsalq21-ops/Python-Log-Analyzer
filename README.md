# Python Log Analyzer

A Python cybersecurity automation tool that analyzes authentication logs and detects suspicious failed login attempts.

## Features

- Reads authentication log files
- Detects failed SSH login attempts
- Detects sudo authentication failures
- Extracts usernames and source IP addresses
- Counts failed attempts by IP address
- Detects possible brute-force attacks
- Assigns MEDIUM or HIGH severity
- Saves alerts with timestamps

## Severity Levels

- MEDIUM: 3 to 4 failed attempts
- HIGH: 5 or more failed attempts

## Usage

Run the program:

```bash
python3 log_analyzer.py

Enter the log filename:

```text
sample_auth.log
```

## Example Alert

```text
2026-08-16 14:04:54 | Severity: MEDIUM | Possible brute-force attack from 10.0.0.25 | Attempts: 3
```

## Files

- `log_analyzer.py`: Main Python analyzer
- `sample_auth.log`: Sample authentication log
- `security_alerts.txt`: Generated security alerts

