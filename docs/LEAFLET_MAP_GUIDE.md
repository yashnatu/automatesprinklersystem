# Interactive Leaflet Map Guide

The Smart Sprinkler System uses an interactive GPS-based map powered by Leaflet.js to help you visualize and manage your watering zones.

## Features

### 🗺️ Real Map Integration
- **GPS Location**: Automatically centers on your current location
- **Street View**: Standard OpenStreetMap view
- **Satellite View**: High-resolution satellite imagery
- **Zoom Controls**: Zoom in/out to see details
- **Pan**: Click and drag to move around the map

### ✏️ Zone Drawing
- **Polygon Tool**: Draw custom shaped zones
- **Rectangle Tool**: Quick rectangular zones
- **Edit Mode**: Modify existing zone boundaries
- **Delete Zones**: Remove zones you no longer need
- **Real GPS Coordinates**: Precise location tracking

### 💾 Persistent Storage
- Zone coordinates are saved to `data/zone_coordinates.json`
- Automatically loads saved zones on page refresh
- Syncs with your `config.yaml` zone definitions

## How to Use

### 1. Finding Your Property

**Option A: Use GPS (Recommended)**
1. Click the **"📍 Find My Location"** button
2. Allow location access when prompted
3. The map will center on your current location at high zoom

**Option B: Manual Navigation**
1. Use mouse to click and drag the map
2. Use +/- buttons or scroll wheel to zoom
3. Navigate to your property address

### 2. Switching Map Views

Click the **"🛰️ Satellite View"** button to toggle between:
- **Street View**: Shows roads, labels, and POIs
- **Satellite View**: Shows actual satellite imagery

Satellite view is recommended for accurately drawing zone boundaries.

### 3. Drawing Your Zones

**Step-by-step:**

1. **Click "✏️ Edit Zones"**
   - The button changes to "👁️ View Mode"
   - Drawing tools appear on the right side of the map
   - Save button becomes visible

2. **Select a Drawing Tool**
   - **Polygon** (recommended): Draw custom shapes
   - **Rectangle**: Draw rectangles
   
3. **Draw Your Zone**
   
   **For Polygons:**
   - Click to place first point
   - Click to add more points around the zone boundary
   - Double-click to complete the shape
   
   **For Rectangles:**
   - Click and hold at one corner
   - Drag to opposite corner
   - Release to complete

4. **Assign to a Zone**
   - A prompt appears: "Which zone does this area represent?"
   - Enter the zone ID (1, 2, 3, etc.)
   - The polygon will be colored and labeled

5. **Repeat** for all your zones

6. **Click "💾 Save Changes"**
   - Coordinates are saved to the server
   - You'll see a confirmation message

### 4. Editing Existing Zones

1. Click **"✏️ Edit Zones"**
2. Use the edit tools on the right:
   - **Edit layers**: Drag vertices to reshape zones
   - **Delete layers**: Remove zones completely
3. Click **"💾 Save Changes"** when done

### 5. Viewing Zone Information

**Quick View (Popup):**
- Click any zone polygon on the map
- A popup shows:
  - Zone name
  - Plant type
  - Soil type
  - Base duration
  - "View Details" button

**Full Details Panel:**
- Click "View Details" in the popup (or click zone again)
- The details panel below the map shows:
  - Complete watering schedule
  - Statistics (waterings, skipped, water saved)
  - Next scheduled watering time
  - Action buttons (Water Now, Skip Next, Check Status)

## Zone Colors

Each zone is automatically assigned a color:
- Zone 1: 🟢 Green (#4ade80)
- Zone 2: 🔵 Blue (#60a5fa)
- Zone 3: 🟡 Yellow (#fbbf24)
- Zone 4: 🟣 Purple (#c084fc)
- Zone 5: 🔴 Red (#f87171)
- Zone 6: 🟢 Emerald (#34d399)
- Zone 7: 🟠 Orange (#fb923c)
- Zone 8: 🟣 Violet (#a78bfa)

Colors cycle if you have more than 8 zones.

## Map Controls

### Built-in Leaflet Controls
- **Zoom**: +/- buttons in top-left corner
- **Mouse Wheel**: Scroll to zoom in/out
- **Click & Drag**: Pan the map
- **Double Click**: Zoom in one level

### Drawing Controls (Edit Mode Only)
Located on the right side of the map:
- **Draw Polygon**: Freeform shape tool
- **Draw Rectangle**: Rectangle tool
- **Edit Layers**: Modify existing shapes
- **Delete Layers**: Remove shapes

### Dashboard Buttons
- **📍 Find My Location**: Center on GPS coordinates
- **✏️ Edit Zones** / **👁️ View Mode**: Toggle editing
- **💾 Save Changes**: Persist zone boundaries
- **🛰️ Satellite View** / **🗺️ Street View**: Toggle map type

## Best Practices

### For Accurate Zone Mapping

1. **Use Satellite View**: Much easier to see actual property boundaries
2. **Zoom In**: Use high zoom (18-20) for precise boundaries
3. **Follow Natural Boundaries**: 
   - Fence lines
   - Driveways
   - Sidewalks
   - Garden bed edges
4. **Avoid Overlaps**: Zones shouldn't overlap (system will warn you)
5. **Be Realistic**: Draw zones that match your actual sprinkler coverage

### Zone Organization Tips

1. **Match Physical Layout**: 
   - Front yard = Zone 1
   - Backyard = Zone 2
   - Side yards = Zones 3, 4
   - Gardens = Zones 5+

2. **Group by Water Needs**:
   - Similar plant types together
   - Similar soil types together
   - Similar sun exposure together

3. **Consider Coverage**:
   - One zone = One valve/controller output
   - Don't make zones larger than your sprinkler can cover
   - Break large areas into multiple zones if needed

## Troubleshooting

### Map Not Loading
- **Check Internet**: Map tiles require internet connection
- **Browser Console**: Press F12 and check for errors
- **Firewall**: Ensure access to:
  - `unpkg.com` (Leaflet library)
  - `openstreetmap.org` (street tiles)
  - `arcgisonline.com` (satellite tiles)

### Location Not Working
- **Allow Permission**: Click "Allow" when browser asks for location
- **HTTPS Required**: Geolocation only works on HTTPS (or localhost)
- **Manual Navigation**: If GPS fails, manually navigate to your address

### Can't Draw Zones
- **Edit Mode**: Make sure you clicked "Edit Zones" button
- **Drawing Tools**: Look for icons on the right side of map
- **Try Again**: If tool gets stuck, click "View Mode" then "Edit Zones" again

### Zones Not Saving
- **Check Console**: Press F12 and look for errors
- **Permission**: Ensure `data/` directory is writable
- **Valid JSON**: Check `data/zone_coordinates.json` is valid
- **Backend Running**: Ensure the Flask server is running

### Zone Colors Wrong
- **Refresh**: Reload the page
- **Clear Cache**: Hard refresh (Ctrl+Shift+R or Cmd+Shift+R)
- **Check Assignment**: Verify zone ID matches your config.yaml

## Data Storage

### Location
Zone coordinates are stored in:
```
data/zone_coordinates.json
```

### Format
```json
{
  "1": [
    [37.7749, -122.4194],
    [37.7750, -122.4194],
    [37.7750, -122.4193],
    [37.7749, -122.4193]
  ],
  "2": [
    [37.7751, -122.4195],
    [37.7752, -122.4195],
    [37.7752, -122.4194],
    [37.7751, -122.4194]
  ]
}
```

Each zone ID maps to an array of [latitude, longitude] coordinates.

### Backup
To backup your zone boundaries:
```bash
cp data/zone_coordinates.json data/zone_coordinates_backup.json
```

### Restore
To restore from backup:
```bash
cp data/zone_coordinates_backup.json data/zone_coordinates.json
```

## Advanced Usage

### Manually Editing Coordinates

You can manually edit `data/zone_coordinates.json`:

1. Find coordinates on Google Maps:
   - Right-click on map → "What's here?"
   - Copy latitude and longitude

2. Edit the JSON file:
   ```json
   {
     "1": [
       [YOUR_LAT, YOUR_LNG],
       [YOUR_LAT, YOUR_LNG],
       ...
     ]
   }
   ```

3. Restart the dashboard or refresh the page

### Importing from Google Earth

1. Draw zones in Google Earth
2. Export as KML
3. Convert KML coordinates to JSON format
4. Paste into `zone_coordinates.json`

### Sharing Coordinates

To share your zone layout with another property:
1. Copy `zone_coordinates.json`
2. Adjust zone IDs to match target property
3. Fine-tune coordinates as needed

## Privacy & Security

### Data Privacy
- **GPS data is NOT saved**: Only used to center the map
- **Location permission**: Required only for "Find My Location" feature
- **Coordinates stored locally**: Only on your server, not sent anywhere
- **No external tracking**: Map tiles are cached where possible

### Security
- **Local network only**: Dashboard accessible only on your network
- **No API keys required**: Uses free map tile services
- **HTTPS recommended**: For production deployments

## Technical Details

### Libraries Used
- **Leaflet.js** v1.9.4: Core mapping library
- **Leaflet.draw** v1.0.4: Drawing and editing tools
- **OpenStreetMap**: Free street map tiles
- **ArcGIS/Esri**: Free satellite imagery tiles

### Map Configuration
- **Default zoom**: 18 (high detail)
- **Max zoom**: 22 (street), 19 (satellite)
- **Coordinate system**: WGS84 (standard GPS)
- **Projection**: EPSG:3857 (Web Mercator)

### Browser Compatibility
- ✅ Chrome/Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Mobile browsers (iOS/Android)

### Performance
- **Map tiles**: Cached by browser
- **Zone polygons**: Rendered in real-time
- **Coordinate precision**: 6 decimal places (~10cm accuracy)

## Support

### Resources
- Leaflet documentation: https://leafletjs.com/
- OpenStreetMap: https://www.openstreetmap.org/
- Leaflet.draw: https://github.com/Leaflet/Leaflet.draw

### Getting Help
If you encounter issues:
1. Check the browser console (F12)
2. Verify internet connection
3. Ensure backend is running
4. Check `data/zone_coordinates.json` is valid JSON
5. Review this guide's troubleshooting section

## Future Enhancements

Possible future features:
- Import from Google Maps
- Export to KML/GeoJSON
- Measure area tool
- Zone labels on map
- Zone statistics overlay
- Historical watering heatmap
- Multi-property support
- Offline map caching

---

Happy mapping! 🗺️💧

