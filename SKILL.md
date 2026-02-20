---
name: garmin-health
description: "Access Garmin Connect health, fitness, and exercise data. Use when the user asks about their health metrics, sleep, heart rate, stress, activities, workouts, steps, body composition, training readiness, HRV, VO2max, intensity minutes, hydration, or wants health/fitness reports and monitoring."
homepage: https://github.com/andrepaim/garmin-health-skill
metadata: { "openclaw": { "emoji": "⌚", "requires": { "bins": ["python3"], "env": ["GARMIN_TOKEN_DIR"] }, "install": [{ "id": "pip", "kind": "node", "command": "pip3 install garminconnect", "bins": ["python3"], "label": "Install garminconnect Python library" }] } }
---

# Garmin Health

Fetch health and fitness data from Garmin Connect via `{baseDir}/scripts/garmin.py`.

## Prerequisites

- Python 3.8+
- Install dependency: `pip3 install garminconnect`
- One-time login: `python3 {baseDir}/scripts/garmin.py login <email> <password>`
- Token persists at `~/.garminconnect/` for ~1 year
- Optionally set `GARMIN_TOKEN_DIR` env to customize token storage location

## When to Use

✅ **USE this skill when:**

- "How did I sleep last night?"
- "What's my resting heart rate?"
- "Show my stress levels today"
- "How many steps did I take?"
- "What's my VO2 max?"
- "Give me a weekly health report"
- "What activities did I do this week?"
- "What's my training readiness?"
- "Show my HRV trend"
- Health/fitness monitoring and reports

## When NOT to Use

❌ **DON'T use this skill when:**

- User asks about generic health advice (not their personal data)
- Medical diagnosis or treatment recommendations
- Data from non-Garmin devices
- Real-time GPS tracking

## Commands

All commands output JSON. Use `{baseDir}` to reference the script path.

```bash
SCRIPT="{baseDir}/scripts/garmin.py"

# Daily data (date format: YYYY-MM-DD, defaults to today)
python3 $SCRIPT today                    # Full health summary (stats + HR + stress + sleep + body battery)
python3 $SCRIPT sleep [date]             # Sleep duration, stages, score
python3 $SCRIPT hr [date]                # Heart rate (resting, min, max, timeline)
python3 $SCRIPT stress [date]            # Stress levels throughout the day
python3 $SCRIPT steps [date]             # Step count and distance
python3 $SCRIPT body [date]              # Body composition (weight, BMI, body fat)
python3 $SCRIPT training-readiness [date]# Training readiness score
python3 $SCRIPT hrv [date]               # Heart rate variability
python3 $SCRIPT intensity [date]         # Intensity minutes (moderate + vigorous)
python3 $SCRIPT hydration [date]         # Water intake log

# Activities
python3 $SCRIPT activities [count]       # Recent activities (default: 10)
python3 $SCRIPT activity <id>            # Detailed activity data (HR zones, splits, laps)

# Summaries
python3 $SCRIPT vo2max                   # VO2 Max estimates
python3 $SCRIPT week                     # Weekly stress summary
python3 $SCRIPT goals                    # Active fitness goals
python3 $SCRIPT devices                  # Connected Garmin devices
python3 $SCRIPT report [days]            # Multi-day health report (default: 7)
```

## Generating Reports

For a health report, use `report` command to get raw data, then analyze and format for the user:

```bash
python3 $SCRIPT report 7   # Last 7 days of stats + sleep + stress + activities
```

Key metrics to highlight in reports:
- **Sleep:** Duration, quality score, deep/REM/light stages
- **Resting HR:** Trend direction (lower is better)
- **Stress:** Average level, high-stress periods
- **Steps:** Daily average vs goal
- **Activities:** Type, duration, calories, average HR
- **Training readiness:** Recovery status
- **Body battery:** Energy levels throughout day

## Monitoring (Cron)

Set up periodic health reports via OpenClaw cron:

```json
{
  "name": "Garmin Weekly Report",
  "schedule": { "kind": "cron", "expr": "0 9 * * 1", "tz": "America/Sao_Paulo" },
  "payload": { "kind": "agentTurn", "message": "Generate my Garmin weekly health report using the garmin-health skill. Include sleep quality trends, activity summary, resting HR trend, stress patterns, and actionable insights." },
  "sessionTarget": "isolated"
}
```

## Error Handling

- `GarminConnectAuthenticationError`: Token expired → re-login with `login` command
- `GarminConnectConnectionError`: Garmin servers down → retry later
- If a specific metric returns empty, the user's device may not support it
