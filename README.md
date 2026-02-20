# ⌚ Garmin Health — OpenClaw Skill

An [OpenClaw](https://github.com/openclaw/openclaw) skill that connects to **Garmin Connect** to fetch health, fitness, and exercise data. Ask your AI assistant about sleep, heart rate, stress, activities, body composition, training readiness, HRV, VO2max, and more.

## Features

- 🛌 **Sleep** — Duration, stages, quality score
- ❤️ **Heart Rate** — Resting, min, max, timeline
- 😰 **Stress** — Daily stress levels and patterns
- 🚶 **Steps** — Daily count, distance, goals
- 🏋️ **Activities** — Recent workouts with HR zones, splits, laps
- ⚖️ **Body Composition** — Weight, BMI, body fat
- 🏃 **Training Readiness** — Recovery status
- 💓 **HRV** — Heart rate variability
- 🫁 **VO2 Max** — Fitness estimates
- 🔋 **Body Battery** — Energy levels
- 💧 **Hydration** — Water intake
- 📊 **Reports** — Multi-day health summaries

## Installation

### Via ClawHub (recommended)

```bash
clawhub install garmin-health
```

### Manual

Clone into your OpenClaw skills directory:

```bash
cd ~/.openclaw/skills   # or <workspace>/skills
git clone https://github.com/andrepaim/garmin-health-skill.git garmin-health
```

### Dependencies

```bash
pip3 install garminconnect
```

## Setup

Authenticate with Garmin Connect (one-time):

```bash
python3 scripts/garmin.py login your@email.com your-password
```

This saves a session token to `~/.garminconnect/` that auto-refreshes for ~1 year.

## Usage

Once installed, just ask your OpenClaw agent naturally:

- *"How did I sleep last night?"*
- *"What's my resting heart rate trend?"*
- *"Show my stress levels today"*
- *"Give me a weekly health report"*
- *"What activities did I do this week?"*

## Available Commands

| Command | Description |
|---------|-------------|
| `today` | Full daily health summary |
| `sleep [date]` | Sleep data |
| `hr [date]` | Heart rate data |
| `stress [date]` | Stress levels |
| `steps [date]` | Step count |
| `body [date]` | Body composition |
| `training-readiness [date]` | Training readiness |
| `hrv [date]` | Heart rate variability |
| `intensity [date]` | Intensity minutes |
| `hydration [date]` | Hydration log |
| `activities [count]` | Recent activities |
| `activity <id>` | Activity details |
| `vo2max` | VO2 Max estimates |
| `week` | Weekly summary |
| `goals` | Active goals |
| `devices` | Connected devices |
| `report [days]` | Multi-day report |

All dates use `YYYY-MM-DD` format (defaults to today).

## Configuration (optional)

In `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "garmin-health": {
        "enabled": true,
        "env": {
          "GARMIN_TOKEN_DIR": "~/.garminconnect"
        }
      }
    }
  }
}
```

## License

MIT — see [LICENSE](LICENSE).
