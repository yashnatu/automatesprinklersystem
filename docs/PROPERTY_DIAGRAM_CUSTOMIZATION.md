# Property Diagram Customization Guide

The interactive property diagram provides a visual bird's-eye view of your property with clickable zones. This guide explains how to customize it to match your actual property layout.

## Overview

The property diagram is an SVG-based visualization that shows:
- Your house structure
- Driveway/hardscape areas
- Watering zones (clickable)
- Zone boundaries and labels

## Default Layout

The default diagram includes:
1. **Front Lawn** (Zone 1) - Green area on the left
2. **Backyard** (Zone 2) - Blue area at the bottom
3. **Side Yard** (Zone 3) - Yellow area on the right
4. **Garden Bed** (Zone 4) - Purple ellipse in backyard

## Customizing the Diagram

### Location of the Code

The property diagram is defined in `templates/dashboard.html` inside the SVG element with id `property-svg`.

### Basic Structure

```html
<svg id="property-svg" class="property-svg" viewBox="0 0 800 600">
    <!-- Your zones and house go here -->
</svg>
```

The `viewBox="0 0 800 600"` defines a coordinate system:
- Width: 800 units
- Height: 600 units
- Origin (0,0) is top-left corner

## Modifying Zones

### Adding a New Zone

To add a new zone, add a new `<g>` (group) element:

```html
<!-- Zone: Your New Zone -->
<g id="zone-5" class="zone-group" data-zone-id="5" onclick="selectZone(5)">
    <path class="zone-area" 
          d="M 100 100 L 200 100 L 200 200 L 100 200 Z" 
          fill="#34d399" 
          stroke="#10b981" 
          opacity="0.7"/>
    <text x="150" y="150" class="zone-label">Your Zone Name</text>
</g>
```

**Parameters:**
- `id`: Unique identifier (e.g., `zone-5`)
- `data-zone-id`: Must match your zone ID in `config.yaml`
- `onclick`: Handler function (keep as is)
- `fill`: Main color of the zone
- `stroke`: Border color of the zone
- Text position: Center of your zone area

### Modifying Existing Zones

#### Change Zone Position/Shape

The `d` attribute in the `<path>` element defines the shape:

```html
d="M 50 150 L 350 150 L 350 450 L 50 450 Z"
```

- `M x y` = Move to point (x, y)
- `L x y` = Draw line to point (x, y)
- `Z` = Close the path

**Example: Rectangular zone**
```html
d="M 50 150 L 350 150 L 350 450 L 50 450 Z"
```
This creates a rectangle from (50, 150) to (350, 450).

**Example: Custom polygon**
```html
d="M 100 100 L 200 100 L 250 150 L 200 200 L 100 200 Z"
```
This creates a pentagon shape.

#### Change Zone Color

Update the `fill` and `stroke` attributes:

```html
fill="#4ade80"    <!-- Light green -->
stroke="#22c55e"   <!-- Darker green border -->
```

**Recommended color schemes:**
- **Grass/Lawn**: `fill="#4ade80"` `stroke="#22c55e"` (Green)
- **Garden/Flowers**: `fill="#c084fc"` `stroke="#a855f7"` (Purple)
- **Trees/Shrubs**: `fill="#34d399"` `stroke="#10b981"` (Emerald)
- **Vegetables**: `fill="#fbbf24"` `stroke="#f59e0b"` (Yellow)
- **Backyard/Large Area**: `fill="#60a5fa"` `stroke="#3b82f6"` (Blue)

### Using Different Shapes

#### Rectangle
```html
<rect class="zone-area" x="50" y="150" width="300" height="300" 
      fill="#4ade80" stroke="#22c55e" opacity="0.7" rx="5"/>
```

#### Circle
```html
<circle class="zone-area" cx="400" cy="300" r="100" 
        fill="#4ade80" stroke="#22c55e" opacity="0.7"/>
```

#### Ellipse
```html
<ellipse class="zone-area" cx="450" cy="480" rx="80" ry="40" 
         fill="#c084fc" stroke="#a855f7" opacity="0.7"/>
```

## Customizing the House

### Resize the House

The house is a group of elements starting at position (350, 200):

```html
<rect class="house-structure" x="350" y="200" width="200" height="200" rx="5"/>
```

To resize:
- Change `width` and `height` values
- Adjust window and door positions proportionally

### Move the House

Change the x and y coordinates of all house elements:

```html
<!-- Original: x="350" y="200" -->
<!-- Moved right and down: -->
<rect class="house-structure" x="450" y="300" width="200" height="200" rx="5"/>
```

Remember to update ALL house sub-elements (roof, windows, door, chimney).

### Change House Style

Modify the CSS classes in the `<style>` section:

```css
.house-structure {
    fill: #8b7355;      /* Tan color */
    stroke: #5d4a37;     /* Dark brown border */
    stroke-width: 2;
}

.house-roof {
    fill: #a0522d;      /* Sienna color */
    stroke: #5d4a37;
    stroke-width: 2;
}
```

## Examples

### Example 1: Long Narrow Property

```html
<!-- Front Yard -->
<path class="zone-area" 
      d="M 50 100 L 350 100 L 350 250 L 50 250 Z" 
      fill="#4ade80" stroke="#22c55e" opacity="0.7"/>

<!-- Backyard (long) -->
<path class="zone-area" 
      d="M 50 450 L 750 450 L 750 550 L 50 550 Z" 
      fill="#60a5fa" stroke="#3b82f6" opacity="0.7"/>
```

### Example 2: Corner Lot with Side Yards

```html
<!-- Front Lawn -->
<path d="M 50 200 L 300 200 L 300 400 L 50 400 Z" 
      fill="#4ade80" stroke="#22c55e" opacity="0.7"/>

<!-- Left Side Yard -->
<path d="M 50 150 L 150 150 L 150 450 L 50 450 Z" 
      fill="#fbbf24" stroke="#f59e0b" opacity="0.7"/>

<!-- Right Side Yard -->
<path d="M 650 150 L 750 150 L 750 450 L 650 450 Z" 
      fill="#fbbf24" stroke="#f59e0b" opacity="0.7"/>
```

### Example 3: Multiple Garden Beds

```html
<!-- Garden Bed 1 -->
<ellipse class="zone-area" cx="200" cy="480" rx="60" ry="35" 
         fill="#c084fc" stroke="#a855f7" opacity="0.7"/>

<!-- Garden Bed 2 -->
<ellipse class="zone-area" cx="350" cy="480" rx="60" ry="35" 
         fill="#c084fc" stroke="#a855f7" opacity="0.7"/>

<!-- Garden Bed 3 -->
<ellipse class="zone-area" cx="500" cy="480" rx="60" ry="35" 
         fill="#c084fc" stroke="#a855f7" opacity="0.7"/>
```

## Matching Zone IDs to config.yaml

**IMPORTANT**: The `data-zone-id` attribute must match the zone IDs in your `config.yaml`:

**config.yaml:**
```yaml
zones:
  - name: "Front Lawn"
    id: 1
    # ...

  - name: "Backyard"
    id: 2
    # ...
```

**SVG:**
```html
<g id="zone-1" data-zone-id="1" onclick="selectZone(1)">
    <!-- Zone 1 content -->
</g>

<g id="zone-2" data-zone-id="2" onclick="selectZone(2)">
    <!-- Zone 2 content -->
</g>
```

The system will automatically update the zone labels with the names from your config.

## Tips for Creating Your Diagram

1. **Sketch First**: Draw your property on paper and note key coordinates
2. **Use Graph Paper**: Makes it easier to translate to SVG coordinates
3. **Start Simple**: Begin with basic rectangles, then refine
4. **Test Frequently**: Save and refresh the browser to see changes
5. **Use Semi-Transparent Colors**: The `opacity="0.7"` makes overlapping areas visible
6. **Maintain Proportions**: Keep the house size realistic relative to yard sizes

## Coordinate System Reference

```
(0,0) ────────────────────────── (800,0)
  │                                  │
  │                                  │
  │          Your Property           │
  │                                  │
  │                                  │
(0,600) ──────────────────────── (800,600)
```

Common positions:
- Top-left: (0, 0)
- Top-center: (400, 0)
- Top-right: (800, 0)
- Center: (400, 300)
- Bottom-left: (0, 600)
- Bottom-center: (400, 600)
- Bottom-right: (800, 600)

## Troubleshooting

### Zone not clickable
- Check that `data-zone-id` is set
- Verify `onclick="selectZone(X)"` is present
- Ensure zone ID matches config.yaml

### Zone not displaying
- Check SVG syntax (closing tags, quotes)
- Verify coordinates are within viewBox (0-800, 0-600)
- Check browser console for errors

### Zone label not visible
- Adjust text x/y coordinates to center of zone
- Check text color isn't same as background
- Verify `class="zone-label"` is present

### Zone appears but is wrong color
- Clear browser cache
- Check color values are valid hex codes
- Verify opacity is set (0.0 to 1.0)

## Advanced Customization

### Add Decorative Elements

```html
<!-- Tree -->
<circle cx="100" cy="200" r="20" fill="#22c55e" opacity="0.6"/>
<rect x="95" y="220" width="10" height="30" fill="#8b7355"/>

<!-- Fence -->
<line x1="50" y1="150" x2="350" y2="150" 
      stroke="#8b7355" stroke-width="3"/>

<!-- Pool -->
<ellipse cx="600" cy="500" rx="60" ry="40" 
         fill="#0ea5e9" stroke="#0284c7" stroke-width="2"/>
```

### Add Paths/Walkways

```html
<path d="M 350 400 L 650 400" 
      stroke="#808080" 
      stroke-width="30" 
      stroke-linecap="round"/>
```

## Need Help?

If you need assistance customizing your property diagram:
1. Check the browser console for JavaScript errors
2. Validate your SVG syntax
3. Ensure zone IDs match your configuration
4. Test with simple shapes first before adding complexity

Happy customizing! 🏡💧

