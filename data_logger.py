"""
Data Logger Module
Tracks watering events, decisions, and water savings
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLogger:
    """Handles logging of watering events and system data"""
    
    def __init__(self, data_dir: str = 'data'):
        self.data_dir = data_dir
        self.events_file = os.path.join(data_dir, 'watering_events.json')
        self.stats_file = os.path.join(data_dir, 'statistics.json')
        self._ensure_data_dir()
        
    def _ensure_data_dir(self):
        """Create data directory if it doesn't exist"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            logger.info(f"Created data directory: {self.data_dir}")
            
    def log_watering_event(self, zone: Dict, executed: bool, skipped: bool, 
                          reason: str, duration: int, adjustment: float,
                          weather_data: Optional[Dict] = None) -> None:
        """
        Log a watering event
        
        Args:
            zone: Zone configuration
            executed: Whether watering was actually executed
            skipped: Whether watering was skipped due to weather
            reason: Reason for the decision
            duration: Actual duration in minutes
            adjustment: Duration adjustment factor applied
            weather_data: Current weather conditions
        """
        event = {
            'timestamp': datetime.now().isoformat(),
            'zone_id': zone['id'],
            'zone_name': zone['name'],
            'executed': executed,
            'skipped': skipped,
            'reason': reason,
            'duration_minutes': duration,
            'base_duration': zone.get('base_duration', 0),
            'adjustment_factor': adjustment,
            'weather': weather_data['current'] if weather_data and weather_data.get('available') else None
        }
        
        # Calculate water usage/savings
        if skipped:
            # Calculate savings from skipped watering
            base_duration = zone.get('base_duration', duration)
            avg_flow_rate = 20  # liters per minute
            event['water_saved_liters'] = base_duration * avg_flow_rate
            event['water_used_liters'] = 0
        elif executed:
            # Calculate actual water usage
            avg_flow_rate = 20  # liters per minute
            event['water_used_liters'] = duration * avg_flow_rate
            event['water_saved_liters'] = 0
        else:
            event['water_used_liters'] = 0
            event['water_saved_liters'] = 0
            
        self._append_event(event)
        logger.info(f"Logged event for {zone['name']}: {reason}")
        
    def _append_event(self, event: Dict) -> None:
        """Append event to events file"""
        events = self._load_events()
        events.append(event)
        
        with open(self.events_file, 'w') as f:
            json.dump(events, f, indent=2)
            
    def _load_events(self) -> List[Dict]:
        """Load all events from file"""
        if not os.path.exists(self.events_file):
            return []
            
        try:
            with open(self.events_file, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            logger.error("Error reading events file, returning empty list")
            return []
            
    def get_recent_events(self, limit: int = 50) -> List[Dict]:
        """Get most recent watering events"""
        events = self._load_events()
        return events[-limit:] if events else []
        
    def get_zone_history(self, zone_id: int, limit: int = 100) -> List[Dict]:
        """Get watering history for a specific zone"""
        events = self._load_events()
        zone_events = [e for e in events if e['zone_id'] == zone_id]
        return zone_events[-limit:] if zone_events else []
        
    def calculate_statistics(self, days: int = 30) -> Dict:
        """
        Calculate system statistics
        
        Args:
            days: Number of days to include in statistics
            
        Returns:
            Dictionary with various statistics
        """
        from datetime import timedelta
        
        events = self._load_events()
        cutoff_date = datetime.now() - timedelta(days=days)
        
        # Filter events to specified time period
        recent_events = [
            e for e in events 
            if datetime.fromisoformat(e['timestamp']) >= cutoff_date
        ]
        
        if not recent_events:
            return {
                'period_days': days,
                'total_events': 0,
                'total_waterings': 0,
                'total_skipped': 0,
                'skip_rate': 0,
                'water_used_liters': 0,
                'water_saved_liters': 0,
                'efficiency_rate': 0
            }
            
        total_events = len(recent_events)
        executed_events = [e for e in recent_events if e['executed']]
        skipped_events = [e for e in recent_events if e['skipped']]
        
        total_water_used = sum(e.get('water_used_liters', 0) for e in executed_events)
        total_water_saved = sum(e.get('water_saved_liters', 0) for e in skipped_events)
        
        # Calculate what would have been used without optimization
        potential_water_use = total_water_used + total_water_saved
        efficiency_rate = (total_water_saved / potential_water_use * 100) if potential_water_use > 0 else 0
        
        return {
            'period_days': days,
            'total_events': total_events,
            'total_waterings': len(executed_events),
            'total_skipped': len(skipped_events),
            'skip_rate': (len(skipped_events) / total_events * 100) if total_events > 0 else 0,
            'water_used_liters': total_water_used,
            'water_used_gallons': total_water_used * 0.264172,
            'water_saved_liters': total_water_saved,
            'water_saved_gallons': total_water_saved * 0.264172,
            'efficiency_rate': efficiency_rate,
            'avg_duration_minutes': sum(e['duration_minutes'] for e in executed_events) / len(executed_events) if executed_events else 0
        }
        
    def get_zone_statistics(self, zone_id: int, days: int = 30) -> Dict:
        """Get statistics for a specific zone"""
        from datetime import timedelta
        
        events = self.get_zone_history(zone_id, limit=1000)
        cutoff_date = datetime.now() - timedelta(days=days)
        
        recent_events = [
            e for e in events 
            if datetime.fromisoformat(e['timestamp']) >= cutoff_date
        ]
        
        if not recent_events:
            return {
                'zone_id': zone_id,
                'period_days': days,
                'events': 0
            }
            
        executed = [e for e in recent_events if e['executed']]
        skipped = [e for e in recent_events if e['skipped']]
        
        return {
            'zone_id': zone_id,
            'zone_name': recent_events[0]['zone_name'] if recent_events else 'Unknown',
            'period_days': days,
            'events': len(recent_events),
            'waterings': len(executed),
            'skipped': len(skipped),
            'water_used_liters': sum(e.get('water_used_liters', 0) for e in executed),
            'water_saved_liters': sum(e.get('water_saved_liters', 0) for e in skipped)
        }
        
    def export_statistics(self) -> None:
        """Export current statistics to file"""
        stats = {
            'generated_at': datetime.now().isoformat(),
            'last_7_days': self.calculate_statistics(7),
            'last_30_days': self.calculate_statistics(30),
            'all_time': self.calculate_statistics(365)
        }
        
        with open(self.stats_file, 'w') as f:
            json.dump(stats, f, indent=2)
            
        logger.info(f"Exported statistics to {self.stats_file}")
        
    def cleanup_old_events(self, days: int = 365) -> int:
        """
        Remove events older than specified days
        
        Args:
            days: Keep events from last N days
            
        Returns:
            Number of events removed
        """
        from datetime import timedelta
        
        events = self._load_events()
        cutoff_date = datetime.now() - timedelta(days=days)
        
        filtered_events = [
            e for e in events 
            if datetime.fromisoformat(e['timestamp']) >= cutoff_date
        ]
        
        removed_count = len(events) - len(filtered_events)
        
        if removed_count > 0:
            with open(self.events_file, 'w') as f:
                json.dump(filtered_events, f, indent=2)
            logger.info(f"Removed {removed_count} old events")
            
        return removed_count


if __name__ == "__main__":
    # Test the logger
    logger_instance = DataLogger()
    
    # Test zone
    zone = {
        'id': 1,
        'name': 'Test Zone',
        'base_duration': 20
    }
    
    # Test weather
    weather = {
        'available': True,
        'current': {
            'temperature': 25,
            'humidity': 60,
            'wind_speed': 3
        }
    }
    
    # Log a test event
    logger_instance.log_watering_event(
        zone=zone,
        executed=True,
        skipped=False,
        reason="Test watering event",
        duration=15,
        adjustment=0.75,
        weather_data=weather
    )
    
    # Get statistics
    stats = logger_instance.calculate_statistics(30)
    print("\n=== Statistics ===")
    print(f"Total events: {stats['total_events']}")
    print(f"Total waterings: {stats['total_waterings']}")
    print(f"Water used: {stats['water_used_liters']:.1f} L")
    print(f"Water saved: {stats['water_saved_liters']:.1f} L")
    print(f"Efficiency: {stats['efficiency_rate']:.1f}%")


