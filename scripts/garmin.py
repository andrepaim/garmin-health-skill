#!/usr/bin/env python3
"""Garmin Connect CLI — fetch health & fitness data.

Usage:
    garmin.py login <email> <password>   # Authenticate and save token
    garmin.py today                      # Today's health summary
    garmin.py sleep [date]               # Sleep data (default: last night)
    garmin.py hr [date]                  # Heart rate data
    garmin.py stress [date]              # Stress data
    garmin.py steps [date]              # Steps data
    garmin.py activities [count]         # Recent activities (default: 10)
    garmin.py activity <id>              # Activity details
    garmin.py body [date]                # Body composition
    garmin.py training-readiness [date]  # Training readiness score
    garmin.py hrv [date]                 # Heart rate variability
    garmin.py vo2max                     # VO2 Max estimates
    garmin.py week                       # Weekly summary
    garmin.py intensity [date]           # Intensity minutes
    garmin.py hydration [date]           # Hydration log
    garmin.py goals                      # Active goals
    garmin.py devices                    # Connected devices
    garmin.py report [days]              # Health report for N days (default: 7)

Token is stored at ~/.garminconnect/ (auto-refreshes for ~1 year).
"""

import sys
import os
import json
from datetime import datetime, timedelta

TOKEN_DIR = os.path.expanduser(os.environ.get("GARMIN_TOKEN_DIR", "~/.garminconnect"))


def get_client():
    """Get authenticated Garmin Connect client."""
    from garminconnect import Garmin
    client = Garmin()
    client.login(TOKEN_DIR)
    return client


def cmd_login(email, password):
    """Authenticate and save session token."""
    from garminconnect import Garmin
    client = Garmin(email=email, password=password)
    client.login()
    client.garth.dump(TOKEN_DIR)
    os.chmod(TOKEN_DIR, 0o700)
    print(json.dumps({"status": "ok", "name": client.get_full_name(), "token_dir": TOKEN_DIR}))


def cmd_today():
    """Get today's health summary."""
    client = get_client()
    today = datetime.now().strftime("%Y-%m-%d")
    data = {
        "date": today,
        "stats": client.get_stats(today),
        "heart_rate": client.get_heart_rates(today),
        "stress": client.get_stress_data(today),
        "sleep": client.get_sleep_data(today),
        "body_battery": client.get_body_battery(today),
    }
    print(json.dumps(data, default=str))


def cmd_sleep(date=None):
    """Get sleep data."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_sleep_data(date)
    print(json.dumps(data, default=str))


def cmd_hr(date=None):
    """Get heart rate data."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_heart_rates(date)
    print(json.dumps(data, default=str))


def cmd_stress(date=None):
    """Get stress data."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_stress_data(date)
    print(json.dumps(data, default=str))


def cmd_steps(date=None):
    """Get steps data."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_steps_data(date)
    print(json.dumps(data, default=str))


def cmd_activities(count=10):
    """Get recent activities."""
    client = get_client()
    data = client.get_activities(0, int(count))
    print(json.dumps(data, default=str))


def cmd_activity(activity_id):
    """Get activity details."""
    client = get_client()
    data = client.get_activity(activity_id)
    print(json.dumps(data, default=str))


def cmd_body(date=None):
    """Get body composition."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_body_composition(date)
    print(json.dumps(data, default=str))


def cmd_training_readiness(date=None):
    """Get training readiness."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_training_readiness(date)
    print(json.dumps(data, default=str))


def cmd_hrv(date=None):
    """Get heart rate variability."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_hrv_data(date)
    print(json.dumps(data, default=str))


def cmd_vo2max():
    """Get VO2 Max estimates."""
    client = get_client()
    data = client.get_max_metrics("")
    print(json.dumps(data, default=str))


def cmd_week():
    """Get weekly summary."""
    client = get_client()
    today = datetime.now()
    week_start = (today - timedelta(days=today.weekday())).strftime("%Y-%m-%d")
    data = client.get_weekly_stress(week_start)
    print(json.dumps(data, default=str))


def cmd_intensity(date=None):
    """Get intensity minutes."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_intensity_minutes_data(date)
    print(json.dumps(data, default=str))


def cmd_hydration(date=None):
    """Get hydration data."""
    client = get_client()
    date = date or datetime.now().strftime("%Y-%m-%d")
    data = client.get_hydration_data(date)
    print(json.dumps(data, default=str))


def cmd_goals():
    """Get active goals."""
    client = get_client()
    data = client.get_goals("active")
    print(json.dumps(data, default=str))


def cmd_devices():
    """Get connected devices."""
    client = get_client()
    data = client.get_devices()
    print(json.dumps(data, default=str))


def cmd_report(days=7):
    """Generate a health report for the last N days."""
    client = get_client()
    days = int(days)
    today = datetime.now()
    report = {"period": f"last {days} days", "days": []}
    
    for i in range(days):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        try:
            day_data = {
                "date": date,
                "stats": client.get_stats(date),
                "sleep": client.get_sleep_data(date),
                "stress": client.get_stress_data(date),
            }
            report["days"].append(day_data)
        except Exception as e:
            report["days"].append({"date": date, "error": str(e)})
    
    # Recent activities
    try:
        report["recent_activities"] = client.get_activities(0, min(days * 2, 20))
    except Exception as e:
        report["recent_activities_error"] = str(e)
    
    print(json.dumps(report, default=str))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    cmd = sys.argv[1]
    args = sys.argv[2:]
    
    commands = {
        "login": lambda: cmd_login(*args),
        "today": lambda: cmd_today(),
        "sleep": lambda: cmd_sleep(*args),
        "hr": lambda: cmd_hr(*args),
        "stress": lambda: cmd_stress(*args),
        "steps": lambda: cmd_steps(*args),
        "activities": lambda: cmd_activities(*args),
        "activity": lambda: cmd_activity(*args),
        "body": lambda: cmd_body(*args),
        "training-readiness": lambda: cmd_training_readiness(*args),
        "hrv": lambda: cmd_hrv(*args),
        "vo2max": lambda: cmd_vo2max(),
        "week": lambda: cmd_week(),
        "intensity": lambda: cmd_intensity(*args),
        "hydration": lambda: cmd_hydration(*args),
        "goals": lambda: cmd_goals(),
        "devices": lambda: cmd_devices(),
        "report": lambda: cmd_report(*args),
    }
    
    if cmd not in commands:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)
    
    try:
        commands[cmd]()
    except Exception as e:
        print(json.dumps({"error": str(e), "type": type(e).__name__}), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
