# WeatherAPI Integration

This system uses **WeatherAPI** (weatherapi.com) for weather data. Here's why it's great:

## Advantages

✅ **Free Tier Benefits**:
- Up to 1 million calls per month (free)
- No credit card required
- Hourly forecast data (much better than 3-hour intervals)
- Current weather conditions
- Up to 3 days forecast
- Historical weather (limited)

✅ **Better Data**:
- More accurate precipitation probability per hour
- Detailed hourly forecasts (not just 3-hour blocks)
- Rich condition descriptions
- Real-time updates

## Setup Instructions

### 1. Get Your API Key

1. Visit https://www.weatherapi.com/
2. Click "Sign Up Free" (no credit card needed)
3. Verify your email
4. Login to your dashboard
5. Copy your API key from the top of the page

### 2. Add to Your .env File

Create a `.env` file in the project root:

```bash
# Weather API Configuration
WEATHER_API_KEY=your_actual_api_key_here

# Location Settings (use your actual coordinates)
LATITUDE=37.7749
LONGITUDE=-122.4194
TIMEZONE=America/Los_Angeles

# Sprinkler Settings
ENABLE_AUTO_MODE=true
DRY_RUN_MODE=true
```

### 3. Find Your Coordinates

- **Easy way**: Google "my coordinates" from your location
- **Precise way**: Use https://www.latlong.net/
- **Example**: San Francisco = 37.7749, -122.4194

### 4. Set Your Timezone

Use standard timezone names like:
- `America/New_York`
- `America/Chicago`
- `America/Denver`
- `America/Los_Angeles`
- `America/Phoenix`

Full list: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

## API Features Used

### Current Weather
- Temperature (°C)
- Feels like temperature
- Humidity (%)
- Wind speed and direction
- Cloud cover (%)
- Precipitation (mm)
- Condition description

### Forecast (up to 72 hours)
- Hourly temperature
- Hourly humidity
- Hourly wind speed
- Hourly rain probability (%)
- Hourly precipitation amount
- Weather conditions

## Rate Limits

**Free Tier**: 1,000,000 calls/month

With our system checking weather:
- Every scheduled watering: 2 API calls
- Dashboard refresh (30s): 2 API calls per refresh
- Testing: minimal calls

**Estimate**: Even with heavy use, you'll stay well within free tier limits.

## API Response Time

- Typical response: 100-300ms
- Timeout set: 10 seconds (safety)
- Data is cached within the system to minimize calls

## Data Accuracy

WeatherAPI aggregates data from multiple sources:
- National weather services
- Weather stations
- Satellite data
- Weather models

This provides highly accurate local forecasts.

## Privacy

- Location data is only sent to WeatherAPI
- No personal information is shared
- API calls are encrypted (HTTPS)
- No tracking or analytics

## Support

If you have issues with WeatherAPI:
1. Check your API key is correct
2. Verify your account is active
3. Check the WeatherAPI status page
4. Review API documentation: https://www.weatherapi.com/docs/

## Alternative APIs

If you prefer a different weather API, you can modify `weather_service.py` to support:
- OpenWeatherMap
- Tomorrow.io
- Visual Crossing
- NOAA (US only)

The core logic remains the same - just adapt the API calls and response parsing.


