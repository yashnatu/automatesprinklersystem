# 📅 Schedule Indicators Feature

## Overview

The dashboard now shows **upcoming scheduled watering times** for each zone and warns you if you try to manually water when a scheduled watering is coming soon!

---

## What You'll See

### 🏡 Zone Cards Now Show Next Schedule

Each zone card displays:

```
┌─────────────────────────────────────┐
│ Front Lawn                    Zone 1│
│                                     │
│ Base Duration: 20 min               │
│ Soil: loam | Plants: grass         │
│ Last 7 Days: 3 waterings            │
│                                     │
│ ⏰ Next scheduled: Monday 6:00 AM   │
│    (in 2h 30m)                      │
│                                     │
│ [💧 Water] [⏭️ Skip] [🔍 Check]     │
└─────────────────────────────────────┘
```

---

## Visual Indicators

### 🔵 Normal Schedule (More than 1 hour away)

**Blue background** - Next watering is scheduled but not imminent

```
⏰ Next scheduled: Monday 6:00 AM (in 5h 30m)
```

### ⚠️ Warning - Schedule Coming Soon (Less than 1 hour)

**Yellow/Orange background** - Scheduled watering is imminent!

```
⚠️ Next scheduled: Monday 6:00 AM (in 45 minutes)
```

This warns you that automatic watering will happen soon.

---

## How It Prevents Accidental Manual Watering

### When You Click "💧 Water Now"

The system checks how soon the next scheduled watering is:

#### Scenario 1: More than 2 hours away
```
Confirmation: "Start watering Front Lawn?"
```
**→ Normal confirmation, no special warning**

---

#### Scenario 2: 1-2 hours away
```
Confirmation: 
"Note: Front Lawn is scheduled to water in about 1 hour(s).

Proceed with manual watering?"
```
**→ Gentle reminder that scheduled watering is coming**

---

#### Scenario 3: Less than 1 hour away
```
⚠️ WARNING:
"Front Lawn is scheduled to water automatically in 45 minutes!

Are you sure you want to manually water now?"
```
**→ Strong warning to prevent double-watering**

---

## Benefits

### 1. **Prevents Double-Watering**
- You won't accidentally water right before a scheduled watering
- Saves water and prevents overwatering

### 2. **Better Visibility**
- Know exactly when each zone will water next
- Plan manual watering around automatic schedules

### 3. **Informed Decisions**
- If you see schedule coming soon, you can:
  - Wait for automatic watering
  - Or click "Skip Next" and water manually instead

### 4. **Time-Aware Interface**
- Updates every 30 seconds
- Shows countdown to next watering
- Clear visual warnings

---

## Example Scenarios

### Scenario 1: Early Morning Check

**Time:** 5:30 AM  
**Zone 1 Schedule:** 6:00 AM (30 minutes away)

**Dashboard shows:**
```
⚠️ Next scheduled: Today 6:00 AM (in 30 minutes)
```

**If you click "Water Now":**
```
⚠️ WARNING: Front Lawn is scheduled to water 
automatically in 30 minutes!

Are you sure you want to manually water now?
```

**Best action:** Wait 30 minutes for automatic watering!

---

### Scenario 2: Evening Planning

**Time:** 8:00 PM  
**Zone 2 Schedule:** Tomorrow 6:00 AM (10 hours away)

**Dashboard shows:**
```
⏰ Next scheduled: Tuesday 6:00 AM (in 10h)
```

**If you click "Water Now":**
```
Start watering Back Garden?
```

**Action:** Safe to water manually if needed!

---

### Scenario 3: Just After Schedule

**Time:** 6:15 AM (just finished automatic watering)  
**Zone 1 Schedule:** Next is Wednesday 6:00 AM (48 hours away)

**Dashboard shows:**
```
⏰ Next scheduled: Wednesday 6:00 AM (in 2 days)
```

**Status:** No conflict, schedule is far away

---

## Time Display Formats

The system shows time until next watering in human-readable format:

| Time Until | Display |
|------------|---------|
| < 1 hour | "45 minutes" |
| 1-24 hours | "5h 30m" |
| > 24 hours | "2 days" |

**Always updates in real-time!**

---

## How to Use This Feature

### 1. **Check Before Manual Watering**
Before clicking "Water Now", look for the schedule indicator:
- 🔵 Blue = Safe to water manually
- ⚠️ Yellow = Scheduled soon, proceed with caution

### 2. **Plan Your Day**
See all upcoming waterings at a glance:
```
Zone 1: Next in 2h 30m
Zone 2: Next in 3h
Zone 3: Next in 5h 15m
```

### 3. **Avoid Conflicts**
If you want to water manually but see schedule is soon:
- **Option A:** Wait for automatic watering
- **Option B:** Click "Skip Next" then water manually
- **Option C:** Proceed anyway (system will warn you)

---

## Technical Details

### Backend Changes

**New API Response** - `/api/zones` now includes:
```json
{
  "id": 1,
  "name": "Front Lawn",
  "next_run": {
    "found": true,
    "next_run_iso": "2024-10-30T06:00:00",
    "next_run_formatted": "Monday 6:00 AM",
    "time_until": "2h 30m",
    "time_until_minutes": 150,
    "scheduled_today": false
  }
}
```

### Frontend Changes

**Visual Indicators:**
- Schedule display box on each zone card
- Color coding (blue = normal, yellow = soon)
- Real-time countdown

**Smart Warnings:**
- Time-aware confirmation messages
- Different warning levels
- Prevents accidental double-watering

---

## Configuration

No configuration needed! The feature:
- ✅ Automatically enabled
- ✅ Works with existing schedules
- ✅ Updates every 30 seconds
- ✅ Calculates from your `config.yaml`

---

## What If...

**Q: What if I manually water anyway?**
A: The scheduled watering will still happen unless you click "Skip Next"

**Q: Can I disable these warnings?**
A: Not currently, but you can always proceed through the warning

**Q: What if zone has no schedule?**
A: No indicator shown, manual watering works normally

**Q: Does manual watering affect the schedule?**
A: No, scheduled times remain unchanged

**Q: What if I want to replace scheduled watering?**
A: Click "Skip Next" first, then "Water Now"

---

## Best Practices

### ✅ Do This:

1. **Check the indicator** before manual watering
2. **Wait for automatic** if schedule is less than 30 min away
3. **Use "Skip Next"** if you want to water manually instead
4. **Plan ahead** using the schedule display

### ❌ Avoid This:

1. **Don't ignore warnings** - they prevent overwatering
2. **Don't water manually** 5-10 minutes before schedule
3. **Don't forget to skip** if replacing automatic watering

---

## Visual Guide

### Zone Card Layout

```
┌──────────────────────────────────────────┐
│ Zone Name                        Zone ID │  ← Header
├──────────────────────────────────────────┤
│ Base Duration: 20 min                    │
│ Soil: loam | Plants: grass              │  ← Zone Info
│ Last 7 Days: 3 waterings                 │
├──────────────────────────────────────────┤
│ ⏰ Next scheduled: Monday 6:00 AM        │  ← NEW!
│    (in 2h 30m)                           │     Schedule Indicator
├──────────────────────────────────────────┤
│ [💧 Water] [⏭️ Skip] [🔍 Check]          │  ← Actions
└──────────────────────────────────────────┘
```

### Color States

**Blue Box (Normal):**
```css
background: #e3f2fd;
border-left: 3px solid #2196f3;
```
*Next watering > 1 hour away*

**Yellow Box (Warning):**
```css
background: #fff3cd;
border-left: 3px solid #ffc107;
```
*Next watering < 1 hour away*

---

## Real-World Example

### Monday Morning - 5:45 AM

**Your Zones:**

```
┌─────────────────────────────────────┐
│ Front Lawn                    Zone 1│
│ ⚠️ Next scheduled: Today 6:00 AM    │
│    (in 15 minutes)                  │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Back Garden                   Zone 2│
│ ⏰ Next scheduled: Today 6:30 AM    │
│    (in 45 minutes)                  │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Side Yard                     Zone 3│
│ ⏰ Next scheduled: Tuesday 7:00 AM  │
│    (in 1 day)                       │
└─────────────────────────────────────┘
```

**What you see:**
- Zone 1: Yellow warning (15 min away)
- Zone 2: Yellow warning (45 min away)
- Zone 3: Blue normal (tomorrow)

**Best action:** Let automatic watering handle Zones 1 and 2!

---

## Summary

This feature **prevents accidental double-watering** by:

✅ Showing next scheduled time on each zone  
✅ Warning you when schedule is coming soon  
✅ Providing clear visual indicators  
✅ Updating in real-time every 30 seconds  
✅ Letting you make informed decisions  

**Result:** Better control, less water waste, smarter irrigation! 🌱💧

