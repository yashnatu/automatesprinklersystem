# 🎛️ System Controls Feature

## Overview

The dashboard now includes **toggle switches** to control the system's operating modes in real-time! No need to restart or edit files - control everything from the web interface.

---

## 🎚️ Three Control Toggles

### 1. **Auto Mode** 🤖

**Controls:** Whether the system runs automatically on schedules

**States:**
- ✅ **ON** (Green) - Automatic scheduling enabled
  - Zones water based on their configured schedules
  - System makes smart decisions automatically
  - Background scheduler is active

- ❌ **OFF** (Gray) - Manual control only
  - No automatic watering
  - All control through dashboard buttons
  - Scheduler stops running

**When to use:**
- Turn **ON** for normal operation (set and forget)
- Turn **OFF** when you want complete manual control
- Turn **OFF** during system maintenance
- Turn **OFF** during vacations (if you want full stop)

---

### 2. **Operation Mode** 🔧

**Controls:** Whether system actually waters or just simulates

**States:**
- 🟢 **LIVE** (Green) - Real watering mode
  - System controls actual sprinkler hardware
  - Water actually flows
  - ⚠️ Use with caution!

- 🟡 **DRY RUN** (Gray) - Simulation mode
  - System simulates watering
  - No actual water flows
  - Safe for testing
  - Default and recommended for testing

**When to use:**
- **Dry Run** (recommended):
  - Testing the system
  - Learning how it works
  - Verifying schedules
  - Before hardware connection
  
- **Live** (when ready):
  - Production use
  - After successful testing
  - When hardware is connected
  - When you're confident in settings

---

### 3. **Scheduler** ⏰

**Controls:** The background task that triggers scheduled waterings

**States:**
- ✅ **RUNNING** (Green) - Scheduler active
  - Checks schedules continuously
  - Triggers waterings at scheduled times
  - System is operational

- ❌ **STOPPED** (Gray) - Scheduler paused
  - No scheduled waterings will occur
  - Manual watering still works
  - Temporary pause

**When to use:**
- **Running** for normal operation
- **Stopped** when:
  - Temporarily pausing all automatic watering
  - Making configuration changes
  - Testing manual controls only
  - Emergency pause needed

---

## 📱 Dashboard Location

The toggle switches are in the **System Status** card at the top of the dashboard:

```
╔════════════════════════════════════╗
║ ⚙️ System Status                   ║
╠════════════════════════════════════╣
║                                    ║
║ Auto Mode                    [🟢 ON]║
║ Automatic scheduling enabled       ║
║                                    ║
║ Operation Mode               [⚪ OFF]║
║ Dry Run - Safe testing mode        ║
║                                    ║
║ Scheduler                    [🟢 ON]║
║ Background task running            ║
║                                    ║
╚════════════════════════════════════╝
```

---

## 🎯 How to Use

### Toggling a Control

1. **Click the toggle switch** (slide button)
2. **Confirm the action** (popup appears)
3. **Wait for confirmation** (alert message)
4. **See updated status** (UI refreshes)

### Safety Confirmations

#### Auto Mode Toggle
```
Turn ON:  "Start the scheduler? Automatic watering 
          will resume based on schedules."

Turn OFF: (No confirmation - safe action)
```

#### Operation Mode Toggle
```
Dry Run → Live:
"⚠️ DANGER: This will enable LIVE mode!

The system WILL control real sprinklers.

Are you absolutely sure?"

Live → Dry Run:
"⚠️ WARNING: This will enable DRY RUN mode.

No actual watering will occur.

Continue?"
```

#### Scheduler Toggle
```
Start: "Start the scheduler? Automatic watering 
       will resume based on schedules."

Stop:  "Stop the scheduler? No automatic watering 
       will occur until restarted."
```

---

## 🔄 State Combinations

### Common Configurations

#### 1. **Normal Operation** (Recommended)
```
✅ Auto Mode: ON
🟡 Operation Mode: DRY RUN (or LIVE when ready)
✅ Scheduler: RUNNING
```
**Result:** System runs automatically in your chosen mode

---

#### 2. **Testing/Setup**
```
✅ Auto Mode: ON
🟡 Operation Mode: DRY RUN
✅ Scheduler: RUNNING
```
**Result:** System makes decisions but doesn't actually water

---

#### 3. **Manual Control Only**
```
❌ Auto Mode: OFF
🟡 Operation Mode: DRY RUN
❌ Scheduler: STOPPED
```
**Result:** Nothing happens automatically, full manual control

---

#### 4. **Production Ready**
```
✅ Auto Mode: ON
🟢 Operation Mode: LIVE
✅ Scheduler: RUNNING
```
**Result:** Fully automated real watering

---

#### 5. **Temporary Pause**
```
✅ Auto Mode: ON
🟢 Operation Mode: LIVE
❌ Scheduler: STOPPED
```
**Result:** Settings preserved but no automatic watering

---

## ⚠️ Safety Features

### 1. **Confirmation Dialogs**
All potentially dangerous actions require confirmation:
- Enabling Live mode
- Starting/stopping scheduler
- Any state change that affects watering

### 2. **Visual Feedback**
- Toggle switches show current state
- Descriptive text below each toggle
- Color coding (green = active, gray = inactive)

### 3. **Runtime Only**
- Changes affect current session only
- Don't persist to `.env` file
- System reverts to config on restart
- No accidental permanent changes

### 4. **Immediate Revert on Error**
- If toggle fails, UI reverts to previous state
- Error message explains what went wrong
- System remains in safe state

---

## 📋 Real-World Scenarios

### Scenario 1: Going on Vacation

**Goal:** Stop all automatic watering for 2 weeks

**Actions:**
1. Turn **Scheduler** OFF
2. Leave Auto Mode as is
3. Keep Operation Mode as is

**Result:** No waterings occur until you turn Scheduler back ON

---

### Scenario 2: Testing New Schedules

**Goal:** Test new zone configurations safely

**Actions:**
1. Turn **Auto Mode** ON
2. Set **Operation Mode** to DRY RUN
3. Turn **Scheduler** ON
4. Watch the logs

**Result:** System follows schedules but doesn't water

---

### Scenario 3: Manual Watering Day

**Goal:** Water manually today, skip all automatic waterings

**Actions:**
1. Turn **Scheduler** OFF
2. Use "Water Now" buttons as needed
3. Turn Scheduler back ON when done

**Result:** Manual control, no automatic interference

---

### Scenario 4: Emergency Rain

**Goal:** Quick stop all watering, rain is falling

**Actions:**
1. Turn **Scheduler** OFF (quickest action)
   OR
2. Turn **Auto Mode** OFF

**Result:** All automatic watering stops immediately

---

### Scenario 5: Going Live

**Goal:** Transition from testing to production

**Actions:**
1. Confirm everything works in Dry Run
2. Verify hardware connections
3. Turn **Operation Mode** to LIVE
4. Confirm the warning
5. Monitor first few waterings

**Result:** System now controls real sprinklers

---

## 🔧 Technical Details

### API Endpoints

**Toggle Auto Mode:**
```
POST /api/system/toggle-auto-mode
Body: { "enable": true/false }
Response: { "success": true, "message": "...", "auto_mode": true }
```

**Toggle Dry Run:**
```
POST /api/system/toggle-dry-run
Body: { "enable": true/false }
Response: { "success": true, "message": "...", "dry_run": true }
```

**Toggle Scheduler:**
```
POST /api/system/toggle-scheduler
Body: { "enable": true/false }
Response: { "success": true, "message": "...", "scheduler_running": true }
```

### State Management

**Runtime Configuration:**
- Changes stored in `config_loader.env_config` (memory)
- Affects current session only
- Auto Mode toggle starts/stops scheduler
- Dry Run toggle affects executor behavior
- Scheduler toggle controls background task

**Persistence:**
- Changes do NOT persist to `.env` file
- System reverts to `.env` settings on restart
- Intentional safety feature
- Edit `.env` for permanent changes

---

## 💡 Best Practices

### ✅ Do This:

1. **Start in Dry Run** - Always test before going live
2. **Use Scheduler toggle for quick pause** - Easiest way to temporarily stop
3. **Keep Auto Mode ON normally** - Let the system do its job
4. **Test in Dry Run first** - Before any configuration change
5. **Monitor after toggling Live** - Watch first few cycles

### ❌ Avoid This:

1. **Don't switch to Live without testing** - Always dry run first
2. **Don't leave in confusing states** - Pick a clear configuration
3. **Don't forget to restart scheduler** - If you turned it off temporarily
4. **Don't toggle rapidly** - Give system time to respond
5. **Don't rely on runtime changes** - Edit `.env` for permanent settings

---

## 🎨 Visual Design

### Toggle Switch States

**OFF (Gray):**
```
[   ○ ────]
```

**ON (Green):**
```
[──── ○   ]
```

### Color Coding

- 🟢 **Green** = Active/Enabled/Running
- ⚪ **Gray** = Inactive/Disabled/Stopped
- 🟡 **Yellow** = Warning/Dry Run mode

### Layout

```
┌─────────────────────────────────┐
│ Control Name              [Toggle]│
│ Current state description        │
└─────────────────────────────────┘
```

---

## 🔍 Troubleshooting

### Toggle Won't Switch

**Problem:** Click toggle but it reverts back

**Solutions:**
1. Check browser console for errors
2. Verify API is responding: `curl http://localhost:5000/api/status`
3. Check server logs for error messages
4. Try refreshing the page
5. Restart the system

---

### Can't Enable Live Mode

**Problem:** Toggle won't stay in Live position

**Possible Causes:**
1. Safety confirmation declined
2. Hardware not configured
3. API error
4. Permission issue

**Solution:**
- Check server logs
- Verify confirmation dialog
- Ensure system is ready for live mode

---

### Scheduler Won't Start

**Problem:** Scheduler toggle won't enable

**Check:**
1. Are there valid schedules in config.yaml?
2. Check server logs for errors
3. Verify Auto Mode is ON
4. Restart the system if needed

---

### State Confusion

**Problem:** Not sure what state system is in

**Solution:**
1. Look at System Status card
2. All three toggles show current state
3. Descriptive text explains each
4. Refresh page if unsure
5. Check logs for actual behavior

---

## 📊 Quick Reference Table

| Toggle | ON Means | OFF Means | Affects |
|--------|----------|-----------|---------|
| **Auto Mode** | Automatic scheduling | Manual only | Scheduler |
| **Operation** | Live watering | Dry run simulation | Executor |
| **Scheduler** | Task running | Task stopped | Triggers |

---

## 🎓 Tutorial: First Time Setup

### Step 1: Initial State
```
✅ Auto Mode: ON
🟡 Dry Run: ON (default)
✅ Scheduler: RUNNING
```

### Step 2: Test the System
- Let it run for a day
- Watch scheduled times
- Check events log
- Verify decisions

### Step 3: Adjust if Needed
- Toggle Scheduler OFF to pause
- Make configuration changes
- Toggle Scheduler back ON

### Step 4: Go Live (When Ready)
- Turn Operation Mode to LIVE
- Confirm you're ready
- Monitor closely
- Enjoy automatic watering!

---

## 🆘 Emergency Actions

### Quick Stop Everything
```
1. Click Scheduler toggle OFF
   OR
2. Click Auto Mode toggle OFF
```

### Resume Normal Operation
```
1. Click Scheduler toggle ON
2. Verify Auto Mode is ON
3. Check Operation Mode is set correctly
```

### Safe Mode
```
1. Turn Operation Mode to DRY RUN
2. Keep Scheduler RUNNING
3. Monitor behavior
4. Switch to LIVE when confident
```

---

## Summary

The system control toggles give you **complete real-time control** over:

✅ **Automatic vs Manual** operation  
✅ **Live vs Dry Run** mode  
✅ **Scheduler Running vs Stopped** state  

**Key Benefits:**
- 🎛️ Instant control without restarts
- 🔒 Safety confirmations prevent accidents
- 👁️ Clear visual feedback of state
- ⚡ Quick toggles for common scenarios
- 🛡️ Changes don't persist (safety feature)

**Use it to confidently control your smart sprinkler system!** 🌱💧

