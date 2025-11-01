# Map Drawing Troubleshooting Guide

## Issue: Drawing Not Appearing on Map

### Quick Fix Checklist

✅ **1. Refresh the page completely**
   ```
   Press Ctrl+Shift+R (Windows/Linux)
   or Cmd+Shift+R (Mac)
   ```
   This clears the cache and reloads all scripts.

✅ **2. Check Browser Console**
   - Press F12 to open Developer Tools
   - Click the "Console" tab
   - Look for any red error messages
   - You should see:
     ```
     Initializing Leaflet map...
     Map created successfully
     ```

✅ **3. Verify Edit Mode is Active**
   - Click "✏️ Edit Zones" button
   - Button should change to "👁️ View Mode" (yellow background)
   - Drawing tools should appear on the RIGHT side of the map
   - Look for a toolbar with polygon and rectangle icons

✅ **4. Check Drawing Tools Appear**
   - After clicking "Edit Zones", you should see drawing icons on the right:
     - Polygon tool (square with dots)
     - Rectangle tool (rectangle icon)
     - Edit tool (pencil icon)
     - Delete tool (trash icon)

✅ **5. Use the Drawing Tool Correctly**
   
   **For Polygon:**
   - Click the polygon icon (square with dots)
   - Click on the map to place first point
   - Keep clicking to add more points
   - **Double-click to complete** the shape
   - A prompt should appear asking for zone ID
   
   **For Rectangle:**
   - Click the rectangle icon
   - Click and hold at one corner
   - Drag to opposite corner
   - Release mouse button
   - A prompt should appear asking for zone ID

### Common Issues

#### Issue 1: No Drawing Tools Visible

**Symptoms:**
- Clicked "Edit Zones" but no toolbar appears on right side
- Button changed to "View Mode" but can't draw

**Solutions:**
1. **Check browser width**: Make sure browser window is wide enough (>800px)
2. **Refresh page**: Clear cache and reload (Ctrl+Shift+R)
3. **Check console**: Look for "Edit mode enabled - draw controls added"
4. **Try zooming out**: Sometimes controls are off-screen, zoom out to see them

#### Issue 2: Drawing Starts but Disappears

**Symptoms:**
- Can click points but shape disappears
- No prompt for zone ID appears

**Solutions:**
1. **Double-click to finish**: You MUST double-click the last point
2. **Check console**: Should see "New shape drawn, assigning to zone..."
3. **Wait for zones to load**: Zones data might not be loaded yet
4. **Reload and wait**: Refresh page and wait 3-5 seconds before drawing

#### Issue 3: Shape Drawn but Not Colored

**Symptoms:**
- Shape appears but stays blue
- No zone ID prompt appears

**Solutions:**
1. **Check zones exist**: Verify `config.yaml` has zones defined
2. **Check console**: Should see zone assignment message
3. **Refresh zones**: Reload the page to refresh zone data

#### Issue 4: "No zones configured" Error

**Symptoms:**
- Error message: "No zones configured. Please add zones to config.yaml first."

**Solutions:**
1. **Check config.yaml**:
   ```yaml
   zones:
     - name: "Front Lawn"
       id: 1
       base_duration: 20
       # ... other settings
   ```
2. **Restart backend**: Stop and restart `python3 main.py`
3. **Check API**: Visit `http://localhost:5000/api/zones` to verify zones load

#### Issue 5: Drawing Tools Don't Respond

**Symptoms:**
- Clicked drawing tool but nothing happens when clicking map
- Tool seems "stuck"

**Solutions:**
1. **Cancel current operation**: Press ESC key
2. **Toggle edit mode**: Click "View Mode" then "Edit Zones" again
3. **Refresh page**: Clear cache and reload
4. **Check zoom level**: Zoom in closer (level 16+)

### Browser Console Messages

#### Good Messages (Everything Working)
```
Initializing Leaflet map...
Map created successfully
Edit mode enabled - draw controls added
New shape drawn, assigning to zone...
Zone 1 (Front Lawn) assigned successfully
```

#### Error Messages

**"Map not initialized yet"**
- Wait a few seconds for map to load
- Refresh the page

**"Cannot read property 'addControl' of undefined"**
- Map didn't initialize properly
- Check internet connection (needed for map tiles)
- Refresh page

**"zonesData is empty"**
- Zones haven't loaded from backend
- Check backend is running
- Visit `/api/zones` to verify data

**"Uncaught ReferenceError: L is not defined"**
- Leaflet library didn't load
- Check internet connection
- Verify CDN links are accessible
- Try refreshing page

### Testing Steps

Follow these steps to test drawing:

1. **Open dashboard**: `http://localhost:5000`
2. **Wait for map**: Should see map tiles load (5-10 seconds)
3. **Open console**: Press F12
4. **Check initialization**: Look for "Map created successfully"
5. **Click "Edit Zones"**: Button turns yellow
6. **Look right**: Drawing toolbar should be on right side of map
7. **Click polygon tool**: Icon on the toolbar
8. **Click map 4 times**: Make a square
9. **Double-click**: Complete the shape
10. **Enter zone ID**: When prompted, enter "1"
11. **Check result**: Shape should turn color and stay on map

### Debug Mode

To enable detailed debugging:

1. Open browser console (F12)
2. Run these commands:
```javascript
// Check if map exists
console.log('Map:', map);

// Check if drawing layer exists
console.log('Drawing layer:', drawnItems);

// Check if zones loaded
console.log('Zones:', zonesData);

// Check edit mode
console.log('Edit mode:', editMode);

// Check draw control
console.log('Draw control:', drawControl);
```

### Network Issues

If map tiles don't load:

1. **Check internet connection**
2. **Check firewall**: Allow access to:
   - `unpkg.com` (Leaflet library)
   - `tile.openstreetmap.org` (map tiles)
   - `server.arcgisonline.com` (satellite tiles)
3. **Try different network**: Sometimes corporate networks block these
4. **Use VPN**: If tiles are blocked in your region

### Still Not Working?

1. **Take screenshot** of browser console (F12 → Console tab)
2. **Note exact steps** that don't work
3. **Check these files**:
   - `templates/dashboard.html` - Frontend code
   - `web_app.py` - Backend API
   - `config.yaml` - Zone configuration

4. **Verify versions**:
   - Leaflet: 1.9.4
   - Leaflet.draw: 1.0.4
   - Browser: Latest version

### Quick Test Script

Paste this in browser console to test:

```javascript
// Test 1: Map exists
if (map) console.log('✓ Map initialized');
else console.error('✗ Map not initialized');

// Test 2: Layers exist
if (drawnItems) console.log('✓ Drawing layer exists');
else console.error('✗ Drawing layer missing');

// Test 3: Zones loaded
if (zonesData && zonesData.length > 0) 
    console.log('✓ Zones loaded:', zonesData.length);
else console.error('✗ No zones loaded');

// Test 4: Libraries loaded
if (typeof L !== 'undefined') console.log('✓ Leaflet loaded');
else console.error('✗ Leaflet not loaded');

// Test 5: Can add a test marker
try {
    L.marker([37.7749, -122.4194]).addTo(map);
    console.log('✓ Can add to map');
} catch(e) {
    console.error('✗ Cannot add to map:', e);
}
```

### Expected Behavior

When working correctly:

1. **Map loads**: See map tiles within 5 seconds
2. **Edit button works**: Changes to "View Mode" when clicked
3. **Tools appear**: Drawing toolbar visible on right
4. **Drawing works**: Can click to place points
5. **Shape completes**: Double-click shows zone ID prompt
6. **Shape stays**: After entering zone ID, shape is colored and remains
7. **Shape saves**: After clicking "Save Changes", coordinates persist

### Contact Info

If all else fails:
- Check Leaflet documentation: https://leafletjs.com/
- Check Leaflet.draw issues: https://github.com/Leaflet/Leaflet.draw/issues
- Verify browser compatibility (Chrome 90+, Firefox 88+, Safari 14+)

---

**Last Updated**: October 30, 2025

