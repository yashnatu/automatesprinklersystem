# 🌱 Smart Sprinkler System - START HERE

Welcome! Your intelligent sprinkler system is ready to set up.

## 🚀 Quick Setup (5 minutes)

### Step 1: Get WeatherAPI Key (2 minutes)

1. Go to **https://www.weatherapi.com/**
2. Click "Sign Up Free" (no credit card needed!)
3. Verify your email and login
4. Copy your API key from the dashboard

### Step 2: Run Setup Script (1 minute)

```bash
./setup.sh
```

The script will:
- Create a Python virtual environment
- Install all dependencies
- Help you configure your API key and location

### Step 3: Test the System (1 minute)

```bash
python3 main.py test
```

This verifies everything works!

### Step 4: Start the System (1 minute)

```bash
python3 main.py
```

Then open your browser to: **http://localhost:5000**

---

## 📖 What You Get

### Beautiful Web Dashboard
- Real-time weather display
- All zones at a glance
- Manual control buttons
- Water savings statistics
- Recent event log

### Smart Water Optimization
The system automatically:
- ✅ Skips watering when rain is forecast
- ✅ Adjusts duration based on temperature
- ✅ Accounts for humidity and evaporation
- ✅ Avoids watering in high winds
- ✅ Tracks how much water you save

### Multi-Zone Support
- Configure unlimited zones
- Different schedules per zone
- Different soil types (clay/loam/sandy)
- Different plants (grass/garden/shrubs/trees)

---

## ⚙️ Configuration

### Set Up Your Zones

Edit `config.yaml` to define your watering zones:

```yaml
zones:
  - name: "Front Lawn"
    id: 1
    base_duration: 20  # minutes
    schedule:
      - time: "06:00"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"
    plant_type: "grass"
```

### Adjust Weather Thresholds

Fine-tune when to skip watering in `config.yaml`:

```yaml
weather_thresholds:
  rain_probability_skip: 70     # Skip if >70% chance of rain
  recent_rain_skip: 5          # Skip if >5mm rain recently
  min_temperature: 10          # Don't water below 10°C
  max_wind_speed: 8            # Don't water if wind >8 m/s
```

---

## 🔒 Safety Features

### Dry Run Mode (Default)
- System simulates watering without activating hardware
- Perfect for testing and development
- See exactly what would happen
- Set `DRY_RUN_MODE=true` in `.env`

### Manual Override
- Skip any scheduled watering from dashboard
- Manually trigger watering anytime
- Emergency stop capability

### Smart Limits
- Maximum 1.5x base duration (even in hot weather)
- Minimum 0.3x base duration
- Configurable limits per zone

---

## 📊 Monitor Your Savings

The dashboard shows:
- Water used (liters/gallons)
- Water saved by skipping unnecessary watering
- Efficiency percentage
- Statistics for 7 days and 30 days

**Example**: If you would normally water 3x per week but the system skips 1 due to rain, that's ~33% water savings!

---

## 🎯 Operating Modes

### Auto Mode (Recommended)
- Set `ENABLE_AUTO_MODE=true`
- System runs schedules automatically
- Makes intelligent decisions based on weather
- You can still manually control from dashboard

### Manual Mode
- Set `ENABLE_AUTO_MODE=false`
- Control everything from dashboard
- No automatic scheduling
- System still provides recommendations

---

## 🔧 Hardware Integration

Currently in **dry-run mode** (safe testing). When ready to connect actual sprinklers:

1. Set `DRY_RUN_MODE=false` in `.env`
2. Edit `scheduler.py` to add your hardware control code
3. Options:
   - Raspberry Pi GPIO pins
   - Smart home integration (Home Assistant, etc.)
   - Network sprinkler controller API
   - Relay modules

---

## 📱 Access From Other Devices

The dashboard runs on your local network. To access from phone/tablet:

1. Find your computer's IP address:
   ```bash
   ifconfig | grep inet
   ```

2. On other devices, go to:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

---

## 🆘 Troubleshooting

### "Weather data unavailable"
- Check `WEATHER_API_KEY` in `.env`
- Verify internet connection
- Make sure lat/long are correct

### "Dependencies missing"
- Run `./setup.sh` again
- Or manually: `pip install -r requirements.txt`

### "Port 5000 already in use"
- Close other apps using port 5000
- Or edit `main.py` to use different port

### Zones not watering
- Check if `ENABLE_AUTO_MODE=true`
- Verify schedules in `config.yaml`
- Look at dashboard events for skip reasons

---

## 📚 Documentation

- **QUICKSTART.md** - Detailed setup guide
- **WEATHERAPI_INFO.md** - Weather API details
- **README.md** - Full system documentation
- **config.yaml** - Zone configuration (with comments)

---

## 💡 Tips

1. **Start with dry-run mode** - Test everything before hardware
2. **Monitor for a week** - See how the system adapts to weather
3. **Adjust thresholds** - Fine-tune based on your local climate
4. **Check savings** - Watch your water usage drop!
5. **Use manual override** - When you need direct control

---

## 🌟 Key Features Summary

| Feature | Benefit |
|---------|---------|
| Weather integration | Automatic optimization |
| Multi-zone support | Different needs per area |
| Web dashboard | Control from anywhere |
| Data logging | Track your savings |
| Dry-run mode | Safe testing |
| Smart scheduling | Set it and forget it |
| Manual override | You're always in control |

---

## 🎉 You're Ready!

Run this command to get started:

```bash
./setup.sh
```

Questions? Check the documentation files or review the code - it's well-commented!

**Enjoy your smart, water-efficient sprinkler system!** 💧🌱


