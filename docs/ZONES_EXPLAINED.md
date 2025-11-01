# 🏡 Watering Zones Explained

## What Are Watering Zones?

**Simple Answer:** A watering zone is a separate area of your lawn/garden that has its own sprinkler system and can be controlled independently.

Think of zones like rooms in your house - each room can have its own thermostat setting. Similarly, each zone can have its own watering schedule and settings.

---

## 🌍 Real-World Example

### Typical Home Setup

```
Your Property:
┌─────────────────────────────────────┐
│  🏠 House                            │
│                                      │
│  Zone 1: Front Lawn (grass)         │
│  └─ Needs water 3x/week, 20 min     │
│                                      │
├──────────────────────────────────────┤
│  Zone 2: Back Garden (vegetables)   │
│  └─ Needs water 3x/week, 15 min     │
│                                      │
│  Zone 3: Side Yard (shrubs)         │
│  └─ Needs water 2x/week, 10 min     │
└──────────────────────────────────────┘
```

### Why Separate Zones?

**Different areas need different watering:**

1. **Front Lawn** (grass in full sun)
   - Needs more frequent watering
   - Longer duration
   - Sandy soil drains fast

2. **Back Garden** (vegetables in partial shade)
   - Moderate watering
   - Rich soil retains moisture
   - More sensitive to overwatering

3. **Side Yard** (shrubs with deep roots)
   - Less frequent watering
   - Shorter duration
   - Clay soil holds water longer

---

## 🔧 How Zones Work in This Application

### Each Zone Has:

#### 1. **Basic Info**
```yaml
name: "Front Lawn"        # What you call it
id: 1                     # Unique number (1, 2, 3...)
```

#### 2. **Watering Schedule**
```yaml
schedule:
  - time: "06:00"         # When to water (6 AM)
    days: ["Monday", "Wednesday", "Friday"]  # Which days
```

#### 3. **Base Duration**
```yaml
base_duration: 20         # How long to water (minutes)
```

#### 4. **Zone Properties**
```yaml
soil_type: "loam"         # clay / loam / sandy
plant_type: "grass"       # grass / garden / shrubs / trees
```

---

## 📋 Complete Zone Configuration Example

### config.yaml

```yaml
zones:
  # ZONE 1: Front Lawn
  - name: "Front Lawn"
    id: 1
    base_duration: 20                    # 20 minutes
    schedule:
      - time: "06:00"                    # 6:00 AM
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"                    # Average drainage
    plant_type: "grass"                  # Grass needs regular water
    
  # ZONE 2: Back Garden
  - name: "Back Garden"
    id: 2
    base_duration: 15                    # 15 minutes
    schedule:
      - time: "06:30"                    # 6:30 AM (30 min after zone 1)
        days: ["Monday", "Thursday", "Saturday"]
    soil_type: "loam"                    # Rich garden soil
    plant_type: "garden"                 # Vegetables
    
  # ZONE 3: Side Yard Shrubs
  - name: "Side Yard"
    id: 3
    base_duration: 10                    # 10 minutes
    schedule:
      - time: "07:00"                    # 7:00 AM
        days: ["Tuesday", "Friday"]      # Only 2x per week
    soil_type: "clay"                    # Retains water well
    plant_type: "shrubs"                 # Deep roots need less water
```

---

## 🚿 How the Application Uses Zones

### Step-by-Step: What Happens Each Day

#### Monday at 6:00 AM (Zone 1 - Front Lawn scheduled)

**1. Scheduler Wakes Up**
```
⏰ It's Monday 6:00 AM
📍 Zone 1 "Front Lawn" is scheduled
```

**2. System Checks Weather**
```
🌤️ Fetching weather data...
   Temperature: 22°C
   Humidity: 65%
   Recent rain: 0mm
   Rain forecast: 15% chance
```

**3. Optimizer Makes Decision**
```
🧠 Analyzing conditions...
   ✓ Not raining
   ✓ No recent rain
   ✓ Low rain forecast
   ✓ Temperature good (22°C)
   ✓ Humidity moderate (65%)
   
   Decision: WATER ✅
   Base duration: 20 minutes
   Adjustments:
   - Season (spring): ×0.8
   - Humidity (normal): ×1.0
   - Soil type (loam): ×1.0
   - Plant type (grass): ×1.0
   
   Final duration: 16 minutes
```

**4. Sprinkler Activates**
```
💧 Watering "Front Lawn" for 16 minutes
   (Saved 4 minutes due to cool spring weather)
```

**5. System Logs Results**
```
📊 Event logged:
   - Zone: Front Lawn
   - Duration: 16 min
   - Water used: 320 liters
   - Reason: Spring conditions, optimal
```

---

#### Monday at 6:30 AM (Zone 2 - Back Garden scheduled)

The process repeats for Zone 2, but with different settings:
- Different base duration (15 min vs 20 min)
- Different plant type (garden needs different calculation)
- Independent decision (might skip even if Zone 1 watered)

---

## 🎛️ Zone Properties Explained

### Soil Types

**Sandy Soil**
```yaml
soil_type: "sandy"
```
- Drains water quickly
- Needs more frequent watering
- Application adjusts: +20% duration
- Example: Beach areas, desert regions

**Loam Soil** (Best for most plants)
```yaml
soil_type: "loam"
```
- Balanced drainage and retention
- Standard watering needs
- Application adjusts: No change (×1.0)
- Example: Most yards, gardens

**Clay Soil**
```yaml
soil_type: "clay"
```
- Retains water longer
- Needs less frequent watering
- Application adjusts: -10% duration
- Example: Heavy, sticky soil

---

### Plant Types

**Grass**
```yaml
plant_type: "grass"
```
- Shallow roots (6-12 inches)
- Needs regular watering
- Application adjusts: Standard (×1.0)
- Typical duration: 15-20 minutes

**Garden** (Vegetables, Flowers)
```yaml
plant_type: "garden"
```
- Medium roots (12-24 inches)
- Needs consistent moisture
- Application adjusts: +10% duration
- Typical duration: 15-18 minutes

**Shrubs**
```yaml
plant_type: "shrubs"
```
- Deep roots (24-48 inches)
- More drought-tolerant
- Application adjusts: -20% duration
- Typical duration: 10-15 minutes

**Trees**
```yaml
plant_type: "trees"
```
- Very deep roots (48+ inches)
- Very drought-tolerant
- Application adjusts: -30% duration
- Typical duration: 8-12 minutes

---

## 🔄 How Zones Work Together

### Example Schedule: Monday

```
6:00 AM  → Zone 1 (Front Lawn) - 20 min → Finishes 6:20 AM
           ⏳ Wait 10 minutes
6:30 AM  → Zone 2 (Back Garden) - 15 min → Finishes 6:45 AM
           ⏳ Zone 3 not scheduled today
           
Result: Total watering time = 35 minutes
        Total water used = ~700 liters
```

### Why Stagger Times?

**Important:** Don't water all zones simultaneously!

❌ **Bad:**
```yaml
Zone 1: time: "06:00"
Zone 2: time: "06:00"  # Same time = BAD
Zone 3: time: "06:00"  # All at once = LOW PRESSURE
```

✅ **Good:**
```yaml
Zone 1: time: "06:00"  # Start first
Zone 2: time: "06:30"  # 30 min later
Zone 3: time: "07:00"  # 30 min later
```

**Reason:** Running multiple zones at once causes:
- Low water pressure
- Uneven watering
- System strain
- Possible hardware damage

---

## 🎯 Zone Configuration Best Practices

### 1. **Separate by Plant Type**
```
✅ Good: One zone for grass, one for garden
❌ Bad: Mixing grass and shrubs in same zone
```

### 2. **Separate by Sun Exposure**
```
✅ Good: Full sun areas separate from shaded areas
❌ Bad: Sunny front lawn + shady side yard in one zone
```

### 3. **Separate by Soil Type**
```
✅ Good: Sandy area separate from clay area
❌ Bad: Mixing different soil types
```

### 4. **Consider Water Pressure**
```
✅ Good: Stagger start times by 20-30 minutes
❌ Bad: All zones start at same time
```

### 5. **Start with Conservative Durations**
```
✅ Good: Start with 15 min, adjust if needed
❌ Bad: Start with 60 min (overwatering)
```

---

## 📱 Managing Zones in the Dashboard

### What You'll See

When you open http://localhost:5000, you'll see each zone displayed:

```
┌─────────────────────────────────────┐
│ Zone 1: Front Lawn                  │
│ ├─ Base Duration: 20 min            │
│ ├─ Schedule: Mon/Wed/Fri at 6:00 AM │
│ ├─ Soil: Loam | Plants: Grass      │
│ ├─ Last 7 days: 3 waterings        │
│ └─ [Water Now] [Skip Next] [Check] │
└─────────────────────────────────────┘
```

### Controls Per Zone

**💧 Water Now** - Manually water this zone immediately
**⏭️ Skip Next** - Skip the next scheduled watering
**🔍 Check** - See if it should water right now (with reasons)

---

## 🏗️ Setting Up Your Zones

### Step 1: Identify Your Physical Zones

Walk around your property and note:
- How many separate sprinkler valves do you have?
- Each valve = one zone

### Step 2: Understand Each Zone

For each zone, determine:
```
Name: _______________
Soil type: Sandy / Loam / Clay
Plant type: Grass / Garden / Shrubs / Trees
Sun exposure: Full sun / Partial / Shade
Current schedule: ___ days/week at ___ minutes
```

### Step 3: Configure in config.yaml

Edit the configuration file:

```yaml
zones:
  - name: "Your Zone Name"
    id: 1                          # Unique number
    base_duration: 20              # Your current duration
    schedule:
      - time: "06:00"              # Your watering time
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"              # Your soil type
    plant_type: "grass"            # Your plant type
```

### Step 4: Test Each Zone

Run the test to verify:
```bash
./test.sh
```

---

## 💡 Common Zone Scenarios

### Scenario 1: Simple Lawn (1 Zone)
```yaml
zones:
  - name: "Lawn"
    id: 1
    base_duration: 20
    schedule:
      - time: "06:00"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"
    plant_type: "grass"
```

### Scenario 2: Front + Back (2 Zones)
```yaml
zones:
  - name: "Front Lawn"
    id: 1
    base_duration: 20
    schedule:
      - time: "06:00"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"
    plant_type: "grass"
    
  - name: "Back Lawn"
    id: 2
    base_duration: 20
    schedule:
      - time: "06:30"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"
    plant_type: "grass"
```

### Scenario 3: Complete Property (3+ Zones)
```yaml
zones:
  - name: "Front Lawn"
    id: 1
    base_duration: 20
    schedule:
      - time: "06:00"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "sandy"
    plant_type: "grass"
    
  - name: "Back Garden"
    id: 2
    base_duration: 15
    schedule:
      - time: "06:30"
        days: ["Monday", "Thursday", "Saturday"]
    soil_type: "loam"
    plant_type: "garden"
    
  - name: "Side Shrubs"
    id: 3
    base_duration: 10
    schedule:
      - time: "07:00"
        days: ["Tuesday", "Friday"]
    soil_type: "clay"
    plant_type: "shrubs"
    
  - name: "Flower Beds"
    id: 4
    base_duration: 12
    schedule:
      - time: "07:15"
        days: ["Monday", "Wednesday", "Friday"]
    soil_type: "loam"
    plant_type: "garden"
```

---

## 🔍 How the System Optimizes Each Zone Independently

### Zone 1: Front Lawn (Full Sun, Grass)
**Monday 6 AM:**
- Temperature: 28°C (hot)
- Humidity: 45% (low)
- **Decision:** Water for 24 min (120% of base)
- **Reason:** Hot, dry conditions need more water

### Zone 2: Back Garden (Partial Shade, Vegetables)
**Monday 6:30 AM:**
- Temperature: 26°C (cooler in shade)
- Humidity: 55% (higher)
- **Decision:** Water for 15 min (100% of base)
- **Reason:** Moderate conditions, standard watering

### Zone 3: Side Shrubs (Full Shade, Deep Roots)
**Tuesday 6 AM:**
- Temperature: 24°C (cool)
- Recent rain: 3mm yesterday
- **Decision:** Skip watering
- **Reason:** Recent rain + shade = adequate moisture

**Key Point:** Each zone gets its own independent analysis!

---

## 📊 Zone Statistics

The dashboard tracks per zone:

```
Front Lawn (Last 30 Days):
├─ Scheduled waterings: 12
├─ Actually watered: 8 (67%)
├─ Skipped: 4 (33%)
├─ Water used: 3,200 L
├─ Water saved: 1,600 L
└─ Efficiency: 33% savings
```

---

## ❓ Common Questions

**Q: How many zones can I have?**
A: Unlimited! Add as many as you need.

**Q: Can zones have different schedules?**
A: Yes! Each zone has its own completely independent schedule.

**Q: What if I only have 1 zone?**
A: Perfect! Just configure one zone. The system works great with any number.

**Q: Can I change zone settings later?**
A: Yes! Just edit config.yaml and restart the system.

**Q: What if zones share a valve?**
A: Then they're one zone. One valve = one zone.

**Q: How do I know my zone IDs?**
A: You assign them yourself (1, 2, 3...). They just need to be unique.

---

## 🎯 Quick Reference

### Zone = Separate Sprinkler Area

**Must Have:**
- ✅ Unique name
- ✅ Unique ID number
- ✅ Base duration (minutes)
- ✅ Schedule (days + times)

**Optional But Important:**
- ✅ Soil type (affects water retention)
- ✅ Plant type (affects water needs)

**System Does:**
- ✅ Checks weather before each zone
- ✅ Makes independent decision per zone
- ✅ Adjusts duration based on zone properties
- ✅ Tracks savings per zone
- ✅ Allows manual control per zone

---

## 🚀 Next Steps

1. **Count your zones** - How many valves/areas?
2. **Identify properties** - What soil and plants?
3. **Edit config.yaml** - Add your zones
4. **Test** - Run `./test.sh`
5. **Start** - Run `./run.sh`
6. **Monitor** - Open http://localhost:5000

---

**Bottom Line:** Zones let you control different areas independently, and the system optimizes each one separately based on its unique needs and weather conditions!** 🌱💧

