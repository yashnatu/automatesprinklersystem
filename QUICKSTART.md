# Quick Start Guide

## Installation

### Option 1: Automated Setup (Recommended)
```bash
./setup.sh
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment file
cp .env.example .env
# Edit .env and add your OpenWeatherMap API key and location
```

## Get Your API Key

1. Go to [WeatherAPI](https://www.weatherapi.com/)
2. Sign up for a free account (no credit card required)
3. Copy your API key from the dashboard
4. Add it to your `.env` file as `WEATHER_API_KEY`

## Configure Your System

Edit `config.yaml` to set up your watering zones:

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

## Test Your Setup

Run the system test to verify everything works:

```bash
python3 main.py test
```

This will:
- Test the weather API connection
- Check optimization logic for each zone
- Verify scheduler configuration
- Display statistics

## Start the System

```bash
python3 main.py
```

The system will:
- Start the automatic scheduler (if enabled)
- Launch the web dashboard at http://localhost:5000
- Begin monitoring weather and optimizing watering schedules

## Access the Dashboard

Open your browser and navigate to:
```
http://localhost:5000
```

From the dashboard you can:
- View current weather conditions
- **Use the interactive map** - GPS-based map with satellite view
- **Draw your watering zones** directly on the map
- Click on zones to see details and control them
- Monitor all zones with real-time information
- Manually trigger watering
- Skip scheduled waterings
- View water savings statistics
- Check recent events

## Operating Modes

### Dry Run Mode (Default)
- System simulates watering without hardware activation
- Safe for testing and development
- Set `DRY_RUN_MODE=true` in `.env`

### Live Mode
- System will control actual sprinkler hardware
- Requires hardware integration
- Set `DRY_RUN_MODE=false` in `.env`

### Auto Mode
- Automatic scheduling based on configuration
- Set `ENABLE_AUTO_MODE=true` in `.env`

### Manual Mode
- Control via web dashboard only
- Set `ENABLE_AUTO_MODE=false` in `.env`

## Key Features

### Dynamic Location Management
Set your location for accurate weather and map data:
- **GPS Location** - Automatically use your current GPS coordinates
- **Custom Address** - Enter any address (automatically geocoded)
- **Weather Synced** - Weather data updates based on your location
- **Map Centered** - Map automatically centers on your property
- **Persistent** - Location saved and reloaded on restart

### Interactive GPS Map
The dashboard features a real GPS-based map of your property:
- **Satellite view** - Toggle between street map and satellite imagery
- **Draw zones** - Outline your watering zones directly on the map
- **Edit zones** - Modify, resize, or delete zone boundaries
- **Click zones** - View detailed information, schedules, and controls
- **Persistent storage** - Zone boundaries are saved automatically
- Color-coded zones for easy identification

### Weather-Based Optimization
The system automatically:
- Skips watering if rain is forecast
- Adjusts duration based on temperature
- Considers humidity and evapotranspiration
- Avoids watering in high winds

### Multi-Zone Support
- Configure different zones with unique schedules
- Different soil types (clay, loam, sandy)
- Different plant types (grass, garden, shrubs, trees)
- Independent control for each zone

### Water Savings Tracking
- Monitors water usage
- Calculates water saved by skipping unnecessary watering
- Tracks efficiency metrics
- Historical data logging

## Troubleshooting

### Weather data unavailable
- Check your API key in `.env` (should be `WEATHER_API_KEY`)
- Verify internet connection
- Ensure latitude/longitude are correct
- Verify your WeatherAPI account is active (free tier works great!)

### Zones not watering
- Check if auto mode is enabled
- Verify schedule configuration in `config.yaml`
- Review recent events in dashboard for skip reasons

### Dashboard not loading
- Ensure port 5000 is not in use
- Check for errors in console output
- Verify Flask is installed correctly

## Hardware Integration

To connect to actual sprinkler hardware, modify `scheduler.py`:

```python
def water_zone(self, zone_id: int, duration: int) -> bool:
    # Add your hardware control code here
    # Examples:
    # - Raspberry Pi GPIO pins
    # - Smart home API (Home Assistant, etc.)
    # - Network sprinkler controller
    pass
```

## File Structure

```
sprinklersystem/
├── main.py                 # Main entry point
├── config.yaml             # Zone and threshold configuration
├── .env                    # Environment variables (API keys, etc.)
├── requirements.txt        # Python dependencies
├── weather_service.py      # Weather data fetching
├── sprinkler_optimizer.py  # Optimization logic
├── scheduler.py            # Scheduling system
├── config_loader.py        # Configuration management
├── data_logger.py          # Data logging and analytics
├── web_app.py             # Web dashboard backend
├── templates/
│   └── dashboard.html     # Web dashboard frontend
└── data/                  # Historical data (auto-created)
    ├── watering_events.json
    └── statistics.json
```

## Tips

1. **Start in Dry Run Mode**: Test the system before connecting hardware
2. **Monitor Weather**: Let the system run for a few days to see how it adapts
3. **Adjust Thresholds**: Fine-tune weather thresholds in `config.yaml`
4. **Review Statistics**: Check water savings in the dashboard
5. **Seasonal Changes**: The system auto-adjusts for seasons

## Support

For issues or questions:
1. Check the console output for error messages
2. Review `config.yaml` and `.env` for configuration errors
3. Run `python3 main.py test` to diagnose problems
4. Check the logs in the `data/` directory

