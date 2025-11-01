# Location Management Feature Guide

## Overview

The Smart Sprinkler System now includes dynamic location management that allows you to set your property location for accurate weather data and map positioning.

## Features

### 📍 Three Location Options

1. **Config Location** (Default)
   - Uses location from `.env` file
   - Set with `LATITUDE` and `LONGITUDE` variables
   - Good for permanent installations

2. **GPS Location**
   - Uses your device's current GPS coordinates
   - Perfect for mobile devices or setting initial location
   - Most accurate for current position

3. **Custom Address**
   - Enter any address worldwide
   - Automatically geocoded to coordinates
   - Best for permanent addresses

## How to Use

### Setting GPS Location

1. Open the dashboard
2. Find the **"📍 Location Settings"** section at the top
3. Click **"📍 Use My GPS Location"**
4. Allow location access when prompted
5. Location is saved and weather updates automatically

```
Current Location: GPS: 37.7749, -122.4194
```

### Setting Custom Address

1. Click **"🏠 Enter Address"**
2. Enter your address (e.g., "123 Main St, San Francisco, CA")
3. Click **"🔍 Find Location"**
4. Confirm the found address
5. Location is saved and applied

```
Current Location: Custom: 123 Main Street, San Francisco, CA, USA
```

### What Happens When You Set Location

✅ **Weather Data Updates** - Weather API fetches data for new location  
✅ **Map Centers** - Map automatically centers on new coordinates  
✅ **Persistent Storage** - Location saved to `data/location_settings.json`  
✅ **Automatic Reload** - Location restored when system restarts  

## Technical Details

### Backend Endpoints

#### GET /api/location
Get current location settings
```json
{
  "type": "gps",
  "latitude": 37.7749,
  "longitude": -122.4194,
  "address": null,
  "updated_at": "2025-10-30T14:00:00"
}
```

#### POST /api/location
Save location settings
```json
{
  "type": "custom",
  "latitude": 37.7749,
  "longitude": -122.4194,
  "address": "123 Main St, San Francisco, CA"
}
```

#### POST /api/geocode
Convert address to coordinates
```json
{
  "address": "123 Main St, San Francisco, CA"
}
```

Response:
```json
{
  "success": true,
  "latitude": 37.7749,
  "longitude": -122.4194,
  "display_name": "123 Main Street, San Francisco, CA, USA"
}
```

### Data Storage

Location settings are stored in:
```
data/location_settings.json
```

Format:
```json
{
  "type": "gps",
  "latitude": 37.7749,
  "longitude": -122.4194,
  "address": null,
  "updated_at": "2025-10-30T14:00:00.000000"
}
```

### Geocoding Service

- **Provider**: OpenStreetMap Nominatim
- **Free**: No API key required
- **Usage**: Address → Coordinates conversion
- **Rate Limit**: 1 request per second (automatic)

## Use Cases

### 1. Mobile Installation
If you're setting up on a laptop or phone at the property:
1. Use **"📍 Use My GPS Location"**
2. System automatically detects where you are
3. Weather and map update instantly

### 2. Remote Setup
Setting up before visiting the property:
1. Click **"🏠 Enter Address"**
2. Enter the property address
3. System geocodes and sets location
4. You can plan zones before arriving

### 3. Multiple Properties
Managing multiple locations:
1. Change address for each property
2. Zone coordinates saved separately
3. Switch between locations as needed

### 4. Weather Testing
Testing with different climates:
1. Enter address in different climate zone
2. See how weather affects scheduling
3. Test optimization logic

## Benefits

### ✅ Accurate Weather Data
- Weather fetched for exact property location
- No more using nearest city weather
- Precise rainfall and temperature data

### ✅ Correct Map Positioning
- Map centers on actual property
- Easier to draw zone boundaries
- Satellite view shows your property

### ✅ Flexible Setup
- Set location before or after installation
- Change location anytime
- No need to edit config files

### ✅ Mobile Friendly
- GPS works on phones/tablets
- Set location while at property
- No coordinates needed

## Examples

### Example 1: Using GPS

```
Dashboard shows:
Current Location: Not set

User clicks: "Use My GPS Location"
Browser prompts: "Allow location access?"
User clicks: "Allow"

System detects: 37.7749, -122.4194
System saves location
Weather API updates
Map centers on coordinates

Dashboard shows:
Current Location: GPS: 37.7749, -122.4194
Weather: Updates for San Francisco, CA
Map: Centers on San Francisco
```

### Example 2: Using Address

```
User clicks: "Enter Address"
User types: "1600 Pennsylvania Avenue, Washington, DC"
User clicks: "Find Location"

System geocodes: 38.8977, -77.0365
Shows: "The White House, 1600 Pennsylvania Avenue, Washington, DC, USA"
User confirms

System saves location
Weather API updates
Map centers on coordinates

Dashboard shows:
Current Location: Custom: The White House, Washington, DC
Weather: Updates for Washington, DC
Map: Centers on White House
```

## Troubleshooting

### GPS Not Working

**Symptom**: "Could not get your location" error

**Solutions**:
1. Allow location permission in browser
2. Use HTTPS (or localhost is fine)
3. Check device has GPS/location services enabled
4. Try using custom address instead

### Address Not Found

**Symptom**: "Address not found" error

**Solutions**:
1. Try more specific address with city and state
2. Use full street name (not abbreviations)
3. Include country if outside US
4. Try coordinates directly if address doesn't work

### Weather Not Updating

**Symptom**: Weather still shows old location

**Solutions**:
1. Wait 30 seconds for auto-refresh
2. Manually refresh page (F5)
3. Check console for API errors
4. Verify weather API key is valid

### Location Not Saved

**Symptom**: Location resets on page reload

**Solutions**:
1. Check `data/` directory exists and is writable
2. Check browser console for save errors
3. Verify backend is running
4. Try setting location again

## Privacy & Security

### Data Privacy
- ✅ GPS coordinates used only for location setting
- ✅ Not tracked or logged beyond save operation
- ✅ Address stored locally on your server
- ✅ No third-party tracking

### Geocoding Privacy
- ⚠️ Address sent to OpenStreetMap Nominatim
- ✅ Free service, no account required
- ✅ No API key needed
- ✅ Public service (respects rate limits)

### Recommendations
- Use GPS for most accurate current location
- Use address for remote/permanent setup
- Location stored locally, not in cloud
- Safe for home automation use

## Advanced Usage

### Programmatic Location Setting

You can set location via API:

```bash
# Set GPS location
curl -X POST http://localhost:5000/api/location \
  -H "Content-Type: application/json" \
  -d '{"type":"gps","latitude":37.7749,"longitude":-122.4194,"address":null}'

# Set custom location
curl -X POST http://localhost:5000/api/location \
  -H "Content-Type: application/json" \
  -d '{"type":"custom","latitude":37.7749,"longitude":-122.4194,"address":"123 Main St, San Francisco, CA"}'
```

### Geocode Address Programmatically

```bash
curl -X POST http://localhost:5000/api/geocode \
  -H "Content-Type: application/json" \
  -d '{"address":"123 Main St, San Francisco, CA"}'
```

### Read Current Location

```bash
curl http://localhost:5000/api/location
```

## Integration with Weather

The location you set is automatically used by:

1. **WeatherService** - Updates internal coordinates
2. **Weather API Calls** - Fetches data for new location
3. **Dashboard Weather Display** - Shows weather for new location
4. **Optimization Logic** - Uses local weather for decisions

## Future Enhancements

Potential improvements:
- [ ] Location history
- [ ] Multiple saved locations
- [ ] Location-based automation rules
- [ ] Geofencing for auto-location
- [ ] Weather station integration
- [ ] Local weather data sources

---

**Feature Added**: October 30, 2025  
**No API Keys Required** - Uses free OpenStreetMap geocoding  
**Works Worldwide** - Set location anywhere on Earth

