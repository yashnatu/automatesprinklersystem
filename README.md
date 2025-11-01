# 💧 Smart Sprinkler System

<div align="center">

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-lightgrey.svg)
![Leaflet](https://img.shields.io/badge/leaflet-1.9.4-green.svg)

**An intelligent irrigation controller that uses real-time weather data to optimize watering schedules and conserve water**

[Features](#-features) •
[Quick Start](#-quick-start) •
[Documentation](#-documentation) •
[Demo](#-demo) •
[Contributing](#-contributing)

</div>

---

## 🌟 Features

### 🌤️ Weather-Based Optimization
- **Real-time weather integration** with WeatherAPI
- **Automatic skip logic** based on:
  - Recent rainfall (past 24 hours)
  - Rain probability forecast (next 48 hours)
  - Temperature and humidity
  - Wind speed
  - Evapotranspiration (ET) rates
- **Smart duration adjustment** adapting to weather conditions

### 🗺️ Interactive GPS Map
- **Leaflet-powered** interactive map with satellite view
- **Draw custom zones** directly on your property
- **GPS location** or custom address support
- **Dynamic geocoding** for worldwide address lookup
- **Zone editing** with drag-and-resize functionality

### 📍 Dynamic Location Management
- **GPS auto-detection** for mobile setup
- **Custom address entry** with automatic geocoding
- **Location persistence** across sessions
- **Weather sync** updates automatically with location changes
- **No API keys required** for geocoding (OpenStreetMap)

### 🏡 Multi-Zone Support
- Configure unlimited watering zones
- Individual schedules per zone
- Different soil types (clay, loam, sandy)
- Different plant types (grass, garden, shrubs, trees)
- Independent control and statistics per zone

### 📊 Web Dashboard
- **Real-time weather display**
- **System status monitoring**
- **Manual zone control**
- **Water savings statistics**
- **Zone scheduling** with countdown timers
- **Event history** and logging
- **Mobile-responsive** design

### 💾 Data Tracking
- **Water usage logging**
- **Savings calculations** (water and cost)
- **Efficiency metrics** over time
- **Historical event data**
- **Per-zone statistics**

### 🛡️ Safety Features
- **Dry-run mode** for safe testing
- **Manual override** capability
- **Automatic failsafe** if weather unavailable
- **Hardware integration** ready

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Free API key from [WeatherAPI](https://www.weatherapi.com/) (no credit card required)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/sprinklersystem.git
cd sprinklersystem
```

2. **Run the automated setup**
```bash
./setup.sh
```

Or manually:
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
```

3. **Configure your API key**

Edit `.env` and add your WeatherAPI key:
```bash
WEATHER_API_KEY=your_api_key_here
```

Get your free API key at: https://www.weatherapi.com/

4. **Configure your zones**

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

5. **Start the system**
```bash
python3 main.py
```

6. **Open the dashboard**

Navigate to: **http://localhost:5000**

---

## 🎯 Usage

### Setting Your Location

1. Click **"📍 Use My GPS Location"** for automatic detection
2. Or click **"🏠 Enter Address"** to enter your property address
3. Location updates weather data and centers the map

### Drawing Your Zones

1. Click **"✏️ Edit Zones"** on the map
2. Click **"🛰️ Satellite View"** for best accuracy
3. Use the **polygon tool** to draw zone boundaries
4. Assign each zone to a zone ID from your config
5. Click **"💾 Save Changes"** to persist

### Monitoring & Control

- **View weather** conditions in real-time
- **Check next watering** times with countdown
- **Manually water** any zone on-demand
- **Skip next watering** if needed
- **Check if zone should water** right now
- **View statistics** on water savings

### Operating Modes

**Dry Run Mode** (default for testing):
```bash
# In .env file
DRY_RUN_MODE=true
```
System simulates watering without hardware activation

**Live Mode** (requires hardware):
```bash
DRY_RUN_MODE=false
```
System controls actual sprinkler hardware

**Auto Mode**:
```bash
ENABLE_AUTO_MODE=true
```
Automatic scheduling based on configuration

---

## 📖 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Detailed setup guide
- **[START_HERE.md](START_HERE.md)** - Beginner-friendly introduction
- **[SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md)** - Technical architecture
- **[docs/LEAFLET_MAP_GUIDE.md](docs/LEAFLET_MAP_GUIDE.md)** - Interactive map usage
- **[docs/LOCATION_FEATURE_GUIDE.md](docs/LOCATION_FEATURE_GUIDE.md)** - Location management
- **[docs/MAP_TROUBLESHOOTING.md](docs/MAP_TROUBLESHOOTING.md)** - Debugging guide

---

## 🎨 Demo

### Dashboard
![Dashboard Overview](docs/images/dashboard.png)

### Interactive Map
![Interactive Map](docs/images/map.png)

### Zone Management
![Zone Details](docs/images/zones.png)

---

## 🏗️ Architecture

```
sprinklersystem/
├── main.py                    # Application entry point
├── weather_service.py         # Weather API integration
├── sprinkler_optimizer.py     # Optimization logic
├── scheduler.py               # Scheduling system
├── web_app.py                 # Flask dashboard backend
├── config_loader.py           # Configuration management
├── data_logger.py             # Data persistence
├── config.yaml                # User configuration
├── templates/
│   └── dashboard.html         # Web dashboard UI
├── data/                      # Generated at runtime
│   ├── watering_events.json
│   ├── statistics.json
│   ├── zone_coordinates.json
│   └── location_settings.json
└── docs/                      # Comprehensive documentation
```

### Technology Stack

- **Backend**: Python 3.8+, Flask 3.0
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Maps**: Leaflet.js 1.9.4, Leaflet.draw 1.0.4
- **Weather**: WeatherAPI.com
- **Geocoding**: OpenStreetMap Nominatim
- **Scheduling**: Python schedule library

---

## 🔧 Configuration

### Weather Thresholds

Customize when watering should be skipped:

```yaml
weather_thresholds:
  rain_probability_skip: 70      # Skip if >70% chance of rain
  recent_rain_skip: 5            # Skip if >5mm rain in 24hrs
  min_temperature: 10            # Skip if temp <10°C
  max_wind_speed: 8              # Skip if wind >8 m/s
  high_humidity_threshold: 80    # Reduce if humidity >80%
  low_humidity_threshold: 30     # Increase if humidity <30%
```

### Seasonal Adjustments

Automatic duration multipliers:

```yaml
seasonal_adjustments:
  spring: 0.8    # 80% of base duration
  summer: 1.2    # 120% of base duration
  fall: 0.7      # 70% of base duration
  winter: 0.3    # 30% of base duration
```

---

## 🔌 Hardware Integration

The system is designed to integrate with sprinkler hardware. Modify `scheduler.py` to connect to your hardware:

### Example: Raspberry Pi GPIO

```python
import RPi.GPIO as GPIO

def water_zone(zone_id, duration):
    pin = ZONE_PINS[zone_id]
    GPIO.output(pin, GPIO.HIGH)
    time.sleep(duration * 60)
    GPIO.output(pin, GPIO.LOW)
```

### Example: Smart Home Integration

```python
import homeassistant.api as ha

def water_zone(zone_id, duration):
    ha.turn_on(f"switch.sprinkler_zone_{zone_id}")
    time.sleep(duration * 60)
    ha.turn_off(f"switch.sprinkler_zone_{zone_id}")
```

---

## 📊 Water Savings

Typical water savings:
- **20-40%** average reduction
- **60%** during rainy seasons
- **10-20%** during dry seasons
- **~30%** annual average

Based on intelligent skip logic and duration adjustments.

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Development Setup

```bash
# Clone and setup
git clone https://github.com/yourusername/sprinklersystem.git
cd sprinklersystem
./setup.sh

# Run in development mode
export FLASK_DEBUG=true
python3 main.py
```

### Reporting Issues

Please use [GitHub Issues](https://github.com/yourusername/sprinklersystem/issues) to report bugs or request features.

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Weather data provided by [WeatherAPI.com](https://www.weatherapi.com/)
- Maps powered by [Leaflet](https://leafletjs.com/) and [OpenStreetMap](https://www.openstreetmap.org/)
- Geocoding by [Nominatim](https://nominatim.org/)
- Icons from system emoji set

---

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

## 📧 Contact

- **Issues**: [GitHub Issues](https://github.com/yourusername/sprinklersystem/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/sprinklersystem/discussions)

---

<div align="center">

**Built with 💧 to save water and automate irrigation**

[⬆ Back to top](#-smart-sprinkler-system)

</div>
