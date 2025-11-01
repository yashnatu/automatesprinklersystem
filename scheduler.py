"""
Scheduler Module
Handles automated scheduling and execution of watering tasks
"""

import schedule
import time
import threading
from datetime import datetime
from typing import Dict, List, Callable
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SprinklerScheduler:
    """Manages scheduling of watering tasks"""
    
    def __init__(self, zones: List[Dict], callback: Callable):
        """
        Initialize scheduler
        
        Args:
            zones: List of zone configurations
            callback: Function to call when watering should occur
                     Signature: callback(zone_id: int) -> None
        """
        self.zones = zones
        self.callback = callback
        self.running = False
        self.scheduler_thread = None
        self.manual_override = {}  # Track manual overrides
        
    def setup_schedules(self) -> None:
        """Set up all zone schedules"""
        schedule.clear()
        
        for zone in self.zones:
            zone_id = zone['id']
            zone_name = zone['name']
            schedules = zone.get('schedule', [])
            
            for sched in schedules:
                time_str = sched['time']
                days = sched.get('days', [])
                
                # Schedule for each specified day
                for day in days:
                    self._schedule_zone(zone_id, zone_name, day, time_str)
                    
        logger.info(f"Configured {len(schedule.jobs)} scheduled tasks")
        
    def _schedule_zone(self, zone_id: int, zone_name: str, day: str, time_str: str) -> None:
        """Schedule a specific zone for a specific day and time"""
        day_map = {
            'Monday': schedule.every().monday,
            'Tuesday': schedule.every().tuesday,
            'Wednesday': schedule.every().wednesday,
            'Thursday': schedule.every().thursday,
            'Friday': schedule.every().friday,
            'Saturday': schedule.every().saturday,
            'Sunday': schedule.every().sunday
        }
        
        if day not in day_map:
            logger.warning(f"Invalid day '{day}' for zone {zone_name}")
            return
            
        # Create a closure to capture zone_id
        def job():
            self._execute_zone(zone_id)
            
        day_map[day].at(time_str).do(job)
        logger.info(f"Scheduled {zone_name} (ID: {zone_id}) for {day} at {time_str}")
        
    def _execute_zone(self, zone_id: int) -> None:
        """Execute watering for a zone"""
        # Check for manual override
        if zone_id in self.manual_override:
            override = self.manual_override[zone_id]
            if override['skip_next']:
                logger.info(f"Skipping zone {zone_id} due to manual override")
                self.manual_override[zone_id]['skip_next'] = False
                return
                
        logger.info(f"Triggering scheduled watering for zone {zone_id}")
        self.callback(zone_id)
        
    def start(self) -> None:
        """Start the scheduler in a background thread"""
        if self.running:
            logger.warning("Scheduler already running")
            return
            
        self.running = True
        self.setup_schedules()
        
        def run_scheduler():
            logger.info("Scheduler started")
            while self.running:
                schedule.run_pending()
                time.sleep(1)
            logger.info("Scheduler stopped")
            
        self.scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        self.scheduler_thread.start()
        
    def stop(self) -> None:
        """Stop the scheduler"""
        logger.info("Stopping scheduler...")
        self.running = False
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=5)
            
    def get_upcoming_jobs(self, limit: int = 10) -> List[Dict]:
        """
        Get upcoming scheduled jobs
        
        Returns:
            List of upcoming jobs with zone info and next run time
        """
        jobs = []
        for job in schedule.jobs[:limit]:
            # Extract zone info from job (this is a bit hacky but works)
            jobs.append({
                'next_run': job.next_run.isoformat() if job.next_run else None,
                'interval': str(job.interval),
                'unit': job.unit,
                'at_time': str(job.at_time) if job.at_time else None
            })
        return jobs
        
    def skip_next_watering(self, zone_id: int) -> None:
        """Manually skip the next scheduled watering for a zone"""
        self.manual_override[zone_id] = {'skip_next': True}
        logger.info(f"Next watering for zone {zone_id} will be skipped")
        
    def clear_override(self, zone_id: int) -> None:
        """Clear manual override for a zone"""
        if zone_id in self.manual_override:
            del self.manual_override[zone_id]
            logger.info(f"Cleared override for zone {zone_id}")
            
    def trigger_manual_watering(self, zone_id: int) -> None:
        """Manually trigger watering for a zone outside of schedule"""
        logger.info(f"Manual watering triggered for zone {zone_id}")
        self.callback(zone_id)
        
    def reload_schedules(self, new_zones: List[Dict]) -> None:
        """Reload schedules with new zone configuration"""
        self.zones = new_zones
        was_running = self.running
        
        if was_running:
            self.stop()
            
        self.setup_schedules()
        
        if was_running:
            self.start()
            
        logger.info("Schedules reloaded")
        
    def get_zone_next_run(self, zone_id: int) -> dict:
        """Get the next scheduled run time for a specific zone"""
        from datetime import datetime, timedelta
        
        # Find the zone
        zone = next((z for z in self.zones if z['id'] == zone_id), None)
        if not zone:
            return {
                'found': False,
                'next_run': None,
                'next_run_iso': None,
                'time_until': None,
                'scheduled_today': False
            }
        
        # Get zone's schedule
        schedules = zone.get('schedule', [])
        if not schedules:
            return {
                'found': False,
                'next_run': None,
                'next_run_iso': None,
                'time_until': None,
                'scheduled_today': False
            }
        
        now = datetime.now()
        next_runs = []
        
        # Calculate next run times for this zone
        for sched in schedules:
            time_str = sched['time']
            days = sched.get('days', [])
            
            # Parse the time
            try:
                hour, minute = map(int, time_str.split(':'))
            except:
                continue
                
            # Check each day in the next week
            for day_offset in range(8):
                check_date = now + timedelta(days=day_offset)
                day_name = check_date.strftime('%A')
                
                if day_name in days:
                    # Create datetime for this scheduled run
                    scheduled_time = check_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
                    
                    # Only include if it's in the future
                    if scheduled_time > now:
                        next_runs.append(scheduled_time)
        
        if next_runs:
            next_run = min(next_runs)
            time_until = next_run - now
            scheduled_today = next_run.date() == now.date()
            
            # Format time until in human-readable form
            total_seconds = int(time_until.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            
            if hours > 24:
                days = hours // 24
                time_until_str = f"{days} day{'s' if days != 1 else ''}"
            elif hours > 0:
                time_until_str = f"{hours}h {minutes}m"
            else:
                time_until_str = f"{minutes} minute{'s' if minutes != 1 else ''}"
            
            return {
                'found': True,
                'next_run': next_run,
                'next_run_iso': next_run.isoformat(),
                'next_run_formatted': next_run.strftime('%A %I:%M %p'),
                'time_until': time_until_str,
                'time_until_minutes': int(time_until.total_seconds() / 60),
                'scheduled_today': scheduled_today
            }
        
        return {
            'found': False,
            'next_run': None,
            'next_run_iso': None,
            'time_until': None,
            'scheduled_today': False
        }


class WateringExecutor:
    """Executes actual watering operations"""
    
    def __init__(self, dry_run: bool = True):
        """
        Initialize executor
        
        Args:
            dry_run: If True, simulate watering without actual execution
        """
        self.dry_run = dry_run
        
    def water_zone(self, zone_id: int, duration: int) -> bool:
        """
        Execute watering for a zone
        
        Args:
            zone_id: Zone ID to water
            duration: Duration in minutes
            
        Returns:
            True if successful
        """
        if self.dry_run:
            logger.info(f"[DRY RUN] Would water zone {zone_id} for {duration} minutes")
            # Simulate watering time (1 second per minute for testing)
            time.sleep(min(duration, 3) / 10)
            return True
        else:
            # In production, this would interface with actual sprinkler hardware
            # Examples:
            # - GPIO pins on Raspberry Pi
            # - Smart home integration (Home Assistant, etc.)
            # - Network-connected sprinkler controller API
            logger.info(f"Watering zone {zone_id} for {duration} minutes")
            
            # Placeholder for actual hardware control
            # gpio.output(zone_pins[zone_id], gpio.HIGH)
            # time.sleep(duration * 60)
            # gpio.output(zone_pins[zone_id], gpio.LOW)
            
            return True
            
    def test_zone(self, zone_id: int) -> bool:
        """
        Test a zone with a short burst
        
        Args:
            zone_id: Zone ID to test
            
        Returns:
            True if successful
        """
        logger.info(f"Testing zone {zone_id}")
        return self.water_zone(zone_id, 1)  # 1 minute test
        
    def emergency_stop(self) -> None:
        """Emergency stop all watering"""
        logger.warning("EMERGENCY STOP - Shutting off all zones")
        
        if not self.dry_run:
            # In production, this would shut off all zones immediately
            # for zone_id in range(1, max_zones + 1):
            #     gpio.output(zone_pins[zone_id], gpio.LOW)
            pass
            
        logger.info("All zones stopped")


if __name__ == "__main__":
    # Test the scheduler
    test_zones = [
        {
            'id': 1,
            'name': 'Test Zone 1',
            'base_duration': 10,
            'schedule': [
                {'time': '06:00', 'days': ['Monday', 'Wednesday', 'Friday']}
            ]
        }
    ]
    
    def test_callback(zone_id):
        print(f"Callback triggered for zone {zone_id}")
        
    scheduler = SprinklerScheduler(test_zones, test_callback)
    scheduler.setup_schedules()
    
    print(f"\n=== Scheduler Test ===")
    print(f"Configured {len(schedule.jobs)} jobs")
    
    upcoming = scheduler.get_upcoming_jobs(5)
    print(f"\nUpcoming jobs:")
    for job in upcoming:
        print(f"  - Next run: {job['next_run']}")


