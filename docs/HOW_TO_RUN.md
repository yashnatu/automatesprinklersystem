# How to Run the Smart Sprinkler System

## The Problem You Just Hit

You saw this error:
```
ModuleNotFoundError: No module named 'yaml'
```

This happens because Python can't find the required packages. They're installed, but in a virtual environment.

## Solution: Always Use the Virtual Environment

You have **two easy ways** to run the system:

---

## ✅ Method 1: Use Helper Scripts (Easiest)

I've created simple scripts that automatically activate the virtual environment:

### Test the System
```bash
./test.sh
```

### Run the System
```bash
./run.sh
```

That's it! No need to remember anything else.

---

## ✅ Method 2: Activate venv Manually

If you prefer manual control:

```bash
# Activate the virtual environment (do this ONCE per terminal session)
source venv/bin/activate

# Now you can run any command
python3 main.py test
python3 main.py
python3 weather_service.py

# When done, deactivate (optional)
deactivate
```

---

## Quick Reference

| What You Want | Command |
|---------------|---------|
| **Test system** | `./test.sh` |
| **Run system** | `./run.sh` |
| **Manual activation** | `source venv/bin/activate` |
| **Check if venv is active** | Look for `(venv)` in prompt |

---

## Current Status

✅ Virtual environment created: `venv/`
✅ All dependencies installed
✅ Ready to run with `./test.sh` or `./run.sh`

---

## Before First Run

Make sure you have:
1. ✅ WeatherAPI key from https://www.weatherapi.com/
2. ✅ Created `.env` file with your configuration

### Create .env File

```bash
cat > .env << 'EOF'
WEATHER_API_KEY=your_key_here
LATITUDE=37.7749
LONGITUDE=-122.4194
TIMEZONE=America/Los_Angeles
ENABLE_AUTO_MODE=true
DRY_RUN_MODE=true
EOF
```

Then edit `.env` and replace `your_key_here` with your actual WeatherAPI key.

---

## Now Try Again!

```bash
./test.sh
```

This will test the system and show you what it can do!


