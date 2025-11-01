"""
Sprinkler Optimizer Module
Implements intelligent watering decisions based on weather and zone configuration
"""

from datetime import datetime
from typing import Dict, Optional, Tuple
import logging
import math

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SprinklerOptimizer:
    """Optimizes sprinkler schedules based on weather and configuration"""
    
    def __init__(self, weather_thresholds: Dict, efficiency_settings: Dict, seasonal_adjustments: Dict):
        self.thresholds = weather_thresholds
        self.efficiency = efficiency_settings
        self.seasonal_adjustments = seasonal_adjustments
        
    def should_water(self, zone: Dict, weather_summary: Dict) -> Tuple[bool, str, float]:
        """
        Determine if a zone should be watered
        
        Returns:
            Tuple of (should_water: bool, reason: str, duration_adjustment: float)
        """
        if not weather_summary['available']:
            logger.warning("Weather data unavailable, defaulting to scheduled watering")
            return True, "Weather data unavailable - proceeding with schedule", 1.0
            
        current = weather_summary['current']
        forecast = weather_summary['forecast']
        
        # Check if currently raining
        if current['recent_rain'] > 0.5:
            return False, f"Currently raining ({current['recent_rain']:.1f}mm recently)", 0.0
            
        # Check recent precipitation
        if current['recent_rain'] >= self.thresholds['recent_rain_skip']:
            return False, f"Recent rainfall sufficient ({current['recent_rain']:.1f}mm)", 0.0
            
        # Check forecast precipitation probability
        if forecast['avg_rain_probability'] >= self.thresholds['rain_probability_skip']:
            return False, f"High chance of rain ({forecast['avg_rain_probability']:.0f}%)", 0.0
            
        # Check temperature
        if current['temperature'] < self.thresholds['min_temperature']:
            return False, f"Temperature too low ({current['temperature']:.1f}°C)", 0.0
            
        # Check wind speed
        if current['wind_speed'] > self.thresholds['max_wind_speed']:
            return False, f"Wind too strong ({current['wind_speed']:.1f} m/s)", 0.0
            
        # If we should water, calculate duration adjustment
        adjustment = self.calculate_duration_adjustment(zone, weather_summary)
        reason = self._build_watering_reason(current, adjustment)
        
        return True, reason, adjustment
        
    def calculate_duration_adjustment(self, zone: Dict, weather_summary: Dict) -> float:
        """
        Calculate watering duration adjustment based on weather and zone properties
        
        Returns:
            Adjustment factor (1.0 = normal, 0.5 = half duration, 1.5 = 50% longer)
        """
        adjustment = 1.0
        current = weather_summary['current']
        et0 = weather_summary.get('et0', 4.0)  # Default ET if not available
        
        # Seasonal adjustment
        season = self._get_current_season()
        seasonal_factor = self.seasonal_adjustments.get(season, 1.0)
        adjustment *= seasonal_factor
        
        # Humidity adjustment
        humidity = current['humidity']
        if humidity >= self.thresholds['high_humidity_threshold']:
            # High humidity = less evaporation = less water needed
            humidity_factor = 0.8
        elif humidity <= self.thresholds['low_humidity_threshold']:
            # Low humidity = more evaporation = more water needed
            humidity_factor = 1.2
        else:
            # Normal humidity
            humidity_factor = 1.0
        adjustment *= humidity_factor
        
        # Temperature adjustment
        temp = current['temperature']
        if temp > 30:
            # Hot weather = more evaporation
            temp_factor = 1.2
        elif temp > 25:
            temp_factor = 1.1
        elif temp < 15:
            temp_factor = 0.8
        else:
            temp_factor = 1.0
        adjustment *= temp_factor
        
        # ET-based adjustment
        if self.efficiency.get('use_et_calculation', True):
            # Normalize ET (typical range 2-8 mm/day)
            et_factor = et0 / 4.0  # 4mm is baseline
            et_factor = max(0.5, min(1.5, et_factor))  # Clamp between 0.5-1.5
            adjustment *= et_factor
            
        # Soil type adjustment
        soil_type = zone.get('soil_type', 'loam')
        soil_factors = {
            'clay': 0.9,    # Retains water well
            'loam': 1.0,    # Balanced
            'sandy': 1.2    # Drains quickly
        }
        adjustment *= soil_factors.get(soil_type, 1.0)
        
        # Plant type adjustment
        plant_type = zone.get('plant_type', 'grass')
        plant_factors = {
            'grass': 1.0,
            'garden': 1.1,
            'shrubs': 0.8,
            'trees': 0.7
        }
        adjustment *= plant_factors.get(plant_type, 1.0)
        
        # Water saving mode
        if self.efficiency.get('water_saving_mode', False):
            adjustment *= self.efficiency.get('water_saving_factor', 0.85)
            
        # Ensure adjustment is reasonable
        adjustment = max(0.3, min(1.5, adjustment))
        
        return round(adjustment, 2)
        
    def _get_current_season(self) -> str:
        """Determine current season based on month"""
        month = datetime.now().month
        
        if month in [3, 4, 5]:
            return 'spring'
        elif month in [6, 7, 8]:
            return 'summer'
        elif month in [9, 10, 11]:
            return 'fall'
        else:
            return 'winter'
            
    def _build_watering_reason(self, current: Dict, adjustment: float) -> str:
        """Build human-readable reason for watering decision"""
        conditions = []
        conditions.append(f"Temp: {current['temperature']:.1f}°C")
        conditions.append(f"Humidity: {current['humidity']}%")
        conditions.append(f"Adjustment: {adjustment:.0%}")
        
        return f"Watering approved - {', '.join(conditions)}"
        
    def calculate_optimal_duration(self, zone: Dict, adjustment: float) -> int:
        """
        Calculate optimal watering duration in minutes
        
        Args:
            zone: Zone configuration
            adjustment: Duration adjustment factor
            
        Returns:
            Duration in minutes
        """
        base_duration = zone.get('base_duration', 15)
        optimal_duration = base_duration * adjustment
        
        # Round to nearest minute, minimum 1 minute
        return max(1, round(optimal_duration))
        
    def get_water_savings_estimate(self, skipped_duration: int) -> Dict:
        """
        Estimate water savings from skipping a watering session
        
        Args:
            skipped_duration: Minutes of watering that were skipped
            
        Returns:
            Dictionary with savings estimates
        """
        # Typical sprinkler flow rate: 15-25 liters per minute
        avg_flow_rate = 20  # liters per minute
        
        water_saved = skipped_duration * avg_flow_rate
        
        # Cost estimate (adjust based on local rates)
        cost_per_liter = 0.002  # $0.002 per liter (example)
        money_saved = water_saved * cost_per_liter
        
        return {
            'duration_minutes': skipped_duration,
            'water_saved_liters': water_saved,
            'water_saved_gallons': water_saved * 0.264172,
            'estimated_cost_saved': money_saved
        }
        
    def analyze_zone_efficiency(self, zone: Dict, historical_data: list) -> Dict:
        """
        Analyze zone watering efficiency over time
        
        Args:
            zone: Zone configuration
            historical_data: List of historical watering records
            
        Returns:
            Efficiency analysis
        """
        if not historical_data:
            return {
                'total_waterings': 0,
                'skipped_count': 0,
                'skip_rate': 0.0,
                'total_water_saved': 0.0
            }
            
        total = len(historical_data)
        skipped = sum(1 for record in historical_data if record['skipped'])
        skip_rate = (skipped / total * 100) if total > 0 else 0
        
        total_saved = sum(
            record.get('water_saved_liters', 0) 
            for record in historical_data 
            if record['skipped']
        )
        
        return {
            'total_waterings': total,
            'skipped_count': skipped,
            'skip_rate': skip_rate,
            'total_water_saved_liters': total_saved,
            'total_water_saved_gallons': total_saved * 0.264172
        }


if __name__ == "__main__":
    # Test the optimizer
    thresholds = {
        'rain_probability_skip': 70,
        'recent_rain_skip': 5,
        'min_temperature': 10,
        'max_wind_speed': 8,
        'high_humidity_threshold': 80,
        'low_humidity_threshold': 30
    }
    
    efficiency = {
        'use_et_calculation': True,
        'water_saving_mode': False,
        'water_saving_factor': 0.85
    }
    
    seasonal = {
        'spring': 0.8,
        'summer': 1.2,
        'fall': 0.7,
        'winter': 0.3
    }
    
    optimizer = SprinklerOptimizer(thresholds, efficiency, seasonal)
    
    # Test zone
    zone = {
        'name': 'Front Lawn',
        'id': 1,
        'base_duration': 20,
        'soil_type': 'loam',
        'plant_type': 'grass'
    }
    
    # Test weather
    weather = {
        'available': True,
        'current': {
            'temperature': 25,
            'humidity': 60,
            'wind_speed': 3,
            'recent_rain': 0
        },
        'forecast': {
            'avg_rain_probability': 20,
            'total_rain_expected': 0
        },
        'et0': 5.0
    }
    
    should_water, reason, adjustment = optimizer.should_water(zone, weather)
    duration = optimizer.calculate_optimal_duration(zone, adjustment)
    
    print(f"\n=== Optimizer Test ===")
    print(f"Should water: {should_water}")
    print(f"Reason: {reason}")
    print(f"Adjustment: {adjustment}")
    print(f"Duration: {duration} minutes (base: {zone['base_duration']})")


