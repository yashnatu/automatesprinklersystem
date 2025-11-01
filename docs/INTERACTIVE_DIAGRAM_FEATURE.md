# Interactive Property Diagram Feature

## Overview

The Smart Sprinkler System now includes an **interactive visual property diagram** that provides a bird's-eye view of your property with clickable watering zones.

## What's New

### Visual Property Layout
- **Bird's-eye view** of your property showing house, driveway, and all watering zones
- **Color-coded zones** for easy identification
- **SVG-based rendering** - scales beautifully on any screen size
- **Realistic house representation** with roof, windows, door, and chimney

### Interactive Features
- **Click any zone** to view detailed information
- **Hover effects** - zones highlight when you mouse over them
- **Selected state** - clicked zones pulse with animation
- **Smooth scrolling** - automatically scrolls to show zone details

### Zone Details Panel
When you click a zone, you'll see:
- Zone name and ID
- Base watering duration
- Soil type and plant type
- Recent watering statistics (7 days)
- Water saved
- **Complete watering schedule** with days and times
- **Next scheduled watering** with countdown
- **Quick action buttons**: Water Now, Skip Next, Check Status

## Layout

The default diagram shows:

```
┌─────────────────────────────────────────────────┐
│                                                 │
│  Front Lawn        [House]        Side Yard     │
│   (Green)         [Driveway]      (Yellow)      │
│                                                 │
│                                                 │
│         Back Garden (Purple)                    │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Default Zones (matching config.yaml)

1. **Front Lawn** (Zone 1)
   - Color: Green (#4ade80)
   - Location: Left side of property
   - Plant type: Grass

2. **Back Garden** (Zone 2)
   - Color: Purple (#c084fc)
   - Location: Entire back area
   - Plant type: Garden (flowers/vegetables)

3. **Side Yard** (Zone 3)
   - Color: Yellow (#fbbf24)
   - Location: Right side of property
   - Plant type: Shrubs

### Non-Watering Elements

- **House**: Brown structure with tan roof
- **Driveway**: Gray hardscape area

## How to Use

### Viewing Zone Information
1. Open the dashboard at `http://localhost:5000`
2. Scroll to the "Property Layout" section
3. Click on any colored zone
4. View the detailed information panel that appears below

### Controlling Zones
From the zone details panel, you can:
- **Water Now**: Manually trigger immediate watering
- **Skip Next**: Skip the next scheduled watering
- **Check Status**: See if the zone should water right now based on current weather

### Understanding the Display

**Zone Colors** indicate different area types:
- 🟢 Green = Lawn/grass areas
- 🟣 Purple = Gardens/flower beds
- 🟡 Yellow = Side yards/shrubs
- 🟤 Brown = House structure
- ⬜ Gray = Driveway/hardscape

**Visual Indicators**:
- Hover: Zone brightens slightly
- Selected: Zone has animated dashed border
- Opacity: All zones are semi-transparent to show overlaps

## Mobile Support

The diagram is fully responsive:
- **Tablets**: Full interactive experience
- **Phones**: Touch-friendly, optimized layout
- **Desktop**: Best experience with hover effects

## Customization

Want to change the layout to match your actual property?

See: **`docs/PROPERTY_DIAGRAM_CUSTOMIZATION.md`**

You can customize:
- Zone positions and shapes
- Zone colors
- House position and size
- Add additional elements (pools, fences, trees)
- Create custom layouts for any property shape

## Technical Details

### Implementation
- **Frontend**: Pure JavaScript + SVG (no external libraries)
- **Backend**: Flask API endpoints (no changes needed)
- **Data Source**: Syncs with `config.yaml` zone definitions
- **Updates**: Real-time data refresh every 30 seconds

### Browser Compatibility
- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support  
- Safari: ✅ Full support
- Mobile browsers: ✅ Touch-optimized

### Performance
- **Lightweight**: ~100 lines of CSS, ~150 lines of JavaScript
- **Fast rendering**: SVG is hardware-accelerated
- **No external dependencies**: Everything built-in

## Benefits

### For Users
1. **Visual clarity**: See your property layout at a glance
2. **Easy navigation**: Click instead of scrolling through lists
3. **Better understanding**: Know exactly which area each zone covers
4. **Quick access**: One-click to zone details and controls

### For System
1. **No additional API calls**: Uses existing zone data
2. **Backward compatible**: Works with existing configuration
3. **Maintainable**: Simple SVG structure, easy to modify
4. **Extensible**: Can add more zones or features easily

## Comparison: Before vs After

### Before (Zone List)
```
🏡 Watering Zones
├─ Front Lawn
│  Base Duration: 20 min | Soil: loam | Plant: grass
│  [💧 Water Now] [⏭️ Skip] [🔍 Check]
│
├─ Back Garden  
│  Base Duration: 15 min | Soil: loam | Plant: garden
│  [💧 Water Now] [⏭️ Skip] [🔍 Check]
│
└─ Side Yard
   Base Duration: 10 min | Soil: sandy | Plant: shrubs
   [💧 Water Now] [⏭️ Skip] [🔍 Check]
```

### After (Interactive Diagram)
```
🏡 Property Layout - Click on a Zone

[Visual SVG diagram of property]

Front Lawn | Back Garden | Side Yard
  (Click any zone to view details)

[Zone Details Panel appears when clicked]
  ├─ Complete schedule information
  ├─ Statistics and history
  ├─ Next watering countdown
  └─ Action buttons
```

## Future Enhancements

Potential additions:
- [ ] Drag-and-drop zone editing
- [ ] Real-time watering animation
- [ ] Weather overlay (rain, sun, wind)
- [ ] Soil moisture indicators
- [ ] Historical watering heatmap
- [ ] Zone-to-zone comparison
- [ ] Photo upload for zones
- [ ] Print/export property layout

## Troubleshooting

### Zone not appearing
- Check that zone ID in SVG matches `config.yaml`
- Verify `data-zone-id` attribute is set correctly

### Details panel not showing
- Check browser console for JavaScript errors
- Verify zone data is loading from API

### Colors look wrong
- Check hex color codes in SVG
- Clear browser cache
- Verify CSS is loading

### Layout looks strange on mobile
- Try rotating device to landscape
- Check viewport meta tag is present
- Clear browser cache

## Files Modified

- `templates/dashboard.html`: Added diagram HTML, CSS, and JavaScript
- `docs/PROPERTY_DIAGRAM_CUSTOMIZATION.md`: Customization guide (new file)
- `docs/INTERACTIVE_DIAGRAM_FEATURE.md`: This document (new file)
- `QUICKSTART.md`: Updated feature list

## Support

For questions or issues with the interactive diagram:
1. Review the customization guide
2. Check browser console for errors
3. Verify `config.yaml` zone definitions
4. Test with browser dev tools network tab

---

**Enjoy your new visual sprinkler control experience!** 🏡💧

