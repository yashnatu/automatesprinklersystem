#!/usr/bin/env python3
"""
Smart Sprinkler System - Main Entry Point
Coordinates all system components and handles watering decisions
"""

import sys
import time
import signal
from datetime import datetime
import logging

from config_loader import ConfigLoader
from weather_service import WeatherService
from sprinkler_optimizer import SprinklerOptimizer
from scheduler import SprinklerScheduler, WateringExecutor
from data_logger import DataLogger
from web_app import SprinklerWebApp

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SmartSprinklerSystem:
    """Main system coordinator"""
    
    def __init__(self):
        logger.info("Initializing Smart Sprinkler System...")
        
        # Load configuration
        self.config = ConfigLoader()
        if not self.config.validate():
            logger.error("Configuration validation failed. Please check your config.yaml and .env files")
            sys.exit(1)
            
        # Initialize components
        env_config = self.config.get_env_config()
        
        self.weather_service = WeatherService(
            api_key=env_config['api_key'],
            latitude=env_config['latitude'],
            longitude=env_config['longitude']
        )
        
        self.optimizer = SprinklerOptimizer(
            weather_thresholds=self.config.get_weather_thresholds(),
            efficiency_settings=self.config.get_efficiency_settings(),
            seasonal_adjustments=self.config.get_seasonal_adjustments()
        )
        
        self.data_logger = DataLogger()
        
        self.executor = WateringExecutor(dry_run=self.config.is_dry_run())
        
        self.scheduler = SprinklerScheduler(
            zones=self.config.get_zones(),
            callback=self.handle_scheduled_watering
        )
        
        self.web_app = SprinklerWebApp(
            config_loader=self.config,
            weather_service=self.weather_service,
            optimizer=self.optimizer,
            scheduler=self.scheduler,
            data_logger=self.data_logger
        )
        
        logger.info("System initialized successfully")
        
    def handle_scheduled_watering(self, zone_id: int):
        """
        Handle a scheduled watering event
        
        Args:
            zone_id: ID of zone to water
        """
        logger.info(f"Processing scheduled watering for zone {zone_id}")
        
        zone = self.config.get_zone_by_id(zone_id)
        if not zone:
            logger.error(f"Zone {zone_id} not found in configuration")
            return
            
        # Get current weather
        weather = self.weather_service.get_weather_summary()
        
        # Make decision
        should_water, reason, adjustment = self.optimizer.should_water(zone, weather)
        
        if should_water:
            # Calculate optimal duration
            duration = self.optimizer.calculate_optimal_duration(zone, adjustment)
            
            # Execute watering
            logger.info(f"Watering {zone['name']}: {duration} min (base: {zone['base_duration']}, adj: {adjustment})")
            success = self.executor.water_zone(zone_id, duration)
            
            # Log the event
            self.data_logger.log_watering_event(
                zone=zone,
                executed=success,
                skipped=False,
                reason=reason,
                duration=duration,
                adjustment=adjustment,
                weather_data=weather
            )
            
            if success:
                logger.info(f"Successfully watered {zone['name']}")
            else:
                logger.error(f"Failed to water {zone['name']}")
        else:
            # Watering skipped
            logger.info(f"Skipping {zone['name']}: {reason}")
            
            # Log the skipped event
            self.data_logger.log_watering_event(
                zone=zone,
                executed=False,
                skipped=True,
                reason=reason,
                duration=0,
                adjustment=0.0,
                weather_data=weather
            )
            
    def start(self):
        """Start the system"""
        logger.info("Starting Smart Sprinkler System")
        logger.info(f"Auto mode: {self.config.is_auto_mode()}")
        logger.info(f"Dry run mode: {self.config.is_dry_run()}")
        logger.info(f"Zones configured: {len(self.config.get_zones())}")
        
        # Display zone information
        for zone in self.config.get_zones():
            logger.info(f"  - {zone['name']} (ID: {zone['id']}): {zone['base_duration']} min base duration")
        
        # Start scheduler if auto mode is enabled
        if self.config.is_auto_mode():
            self.scheduler.start()
            logger.info("Scheduler started - automatic watering enabled")
        else:
            logger.info("Auto mode disabled - manual control only")
            
        # Start web dashboard in background thread
        self.web_app.run_threaded(host='0.0.0.0', port=5000)
        
        logger.info("\n" + "="*60)
        logger.info("Smart Sprinkler System is running!")
        logger.info("Web Dashboard: http://localhost:5000")
        logger.info("Press Ctrl+C to stop")
        logger.info("="*60 + "\n")
        
        # Display current weather
        weather = self.weather_service.get_weather_summary()
        if weather['available']:
            logger.info(f"Current weather: {weather['current']['description']}, "
                       f"{weather['current']['temperature']}°C, "
                       f"{weather['current']['humidity']}% humidity")
        
    def stop(self):
        """Stop the system"""
        logger.info("\nStopping Smart Sprinkler System...")
        
        # Stop scheduler
        if self.scheduler.running:
            self.scheduler.stop()
            
        # Export final statistics
        self.data_logger.export_statistics()
        
        logger.info("System stopped")
        
    def run_test(self):
        """Run a system test"""
        logger.info("\n" + "="*60)
        logger.info("RUNNING SYSTEM TEST")
        logger.info("="*60)
        
        # Test weather service
        logger.info("\n[1/4] Testing Weather Service...")
        weather = self.weather_service.get_weather_summary()
        if weather['available']:
            logger.info(f"  ✓ Weather data retrieved successfully")
            logger.info(f"    Temperature: {weather['current']['temperature']}°C")
            logger.info(f"    Humidity: {weather['current']['humidity']}%")
        else:
            logger.warning("  ✗ Weather data unavailable")
            
        # Test optimizer for each zone
        logger.info("\n[2/4] Testing Optimizer...")
        for zone in self.config.get_zones():
            should_water, reason, adjustment = self.optimizer.should_water(zone, weather)
            duration = self.optimizer.calculate_optimal_duration(zone, adjustment)
            logger.info(f"  Zone: {zone['name']}")
            logger.info(f"    Should water: {should_water}")
            logger.info(f"    Reason: {reason}")
            logger.info(f"    Duration: {duration} min (base: {zone['base_duration']})")
            
        # Test scheduler
        logger.info("\n[3/4] Testing Scheduler...")
        logger.info(f"  Configured jobs: {len(self.scheduler.zones)}")
        
        # Test data logger
        logger.info("\n[4/4] Testing Data Logger...")
        stats = self.data_logger.calculate_statistics(30)
        logger.info(f"  Total events (30 days): {stats['total_events']}")
        logger.info(f"  Water saved: {stats['water_saved_liters']:.1f} L")
        
        logger.info("\n" + "="*60)
        logger.info("TEST COMPLETE")
        logger.info("="*60 + "\n")


def main():
    """Main entry point"""
    system = None
    
    def signal_handler(sig, frame):
        """Handle Ctrl+C gracefully"""
        print("\n")
        if system:
            system.stop()
        sys.exit(0)
        
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        system = SmartSprinklerSystem()
        
        # Check for command line arguments
        if len(sys.argv) > 1 and sys.argv[1] == 'test':
            system.run_test()
        else:
            system.start()
            
            # Keep running
            while True:
                time.sleep(1)
                
    except KeyboardInterrupt:
        if system:
            system.stop()
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()


