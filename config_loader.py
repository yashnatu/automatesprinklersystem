"""
Configuration Loader Module
Loads and validates system configuration from YAML and environment variables
"""

import yaml
import os
from typing import Dict, List, Any
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ConfigLoader:
    """Handles loading and validation of configuration"""
    
    def __init__(self, config_file: str = 'config.yaml'):
        load_dotenv()
        self.config_file = config_file
        self.config = self._load_yaml_config()
        self.env_config = self._load_env_config()
        
    def _load_yaml_config(self) -> Dict:
        """Load configuration from YAML file"""
        try:
            with open(self.config_file, 'r') as f:
                config = yaml.safe_load(f)
                logger.info(f"Loaded configuration from {self.config_file}")
                return config
        except FileNotFoundError:
            logger.error(f"Configuration file {self.config_file} not found")
            raise
        except yaml.YAMLError as e:
            logger.error(f"Error parsing YAML configuration: {e}")
            raise
            
    def _load_env_config(self) -> Dict:
        """Load configuration from environment variables"""
        return {
            'api_key': os.getenv('WEATHER_API_KEY'),
            'latitude': float(os.getenv('LATITUDE', 0)),
            'longitude': float(os.getenv('LONGITUDE', 0)),
            'timezone': os.getenv('TIMEZONE', 'UTC'),
            'auto_mode': os.getenv('ENABLE_AUTO_MODE', 'true').lower() == 'true',
            'dry_run': os.getenv('DRY_RUN_MODE', 'true').lower() == 'true'
        }
        
    def validate(self) -> bool:
        """Validate configuration"""
        errors = []
        
        # Check required environment variables
        if not self.env_config['api_key'] or self.env_config['api_key'] == 'your_api_key_here':
            errors.append("WEATHER_API_KEY not set or invalid")
            
        if self.env_config['latitude'] == 0 or self.env_config['longitude'] == 0:
            errors.append("LATITUDE and LONGITUDE must be set")
            
        # Check required YAML sections
        required_sections = ['weather_thresholds', 'zones', 'seasonal_adjustments']
        for section in required_sections:
            if section not in self.config:
                errors.append(f"Missing required configuration section: {section}")
                
        # Validate zones
        if 'zones' in self.config:
            for zone in self.config['zones']:
                if 'name' not in zone or 'id' not in zone:
                    errors.append(f"Zone missing required fields: {zone}")
                    
        if errors:
            for error in errors:
                logger.error(f"Configuration error: {error}")
            return False
            
        logger.info("Configuration validation passed")
        return True
        
    def get_weather_thresholds(self) -> Dict:
        """Get weather threshold configuration"""
        return self.config.get('weather_thresholds', {})
        
    def get_zones(self) -> List[Dict]:
        """Get sprinkler zones configuration"""
        return self.config.get('zones', [])
        
    def get_seasonal_adjustments(self) -> Dict:
        """Get seasonal adjustment factors"""
        return self.config.get('seasonal_adjustments', {})
        
    def get_efficiency_settings(self) -> Dict:
        """Get water efficiency settings"""
        return self.config.get('efficiency', {})
        
    def get_env_config(self) -> Dict:
        """Get environment configuration"""
        return self.env_config
        
    def is_dry_run(self) -> bool:
        """Check if system is in dry-run mode"""
        return self.env_config['dry_run']
        
    def is_auto_mode(self) -> bool:
        """Check if system is in automatic mode"""
        return self.env_config['auto_mode']
        
    def get_zone_by_id(self, zone_id: int) -> Dict:
        """Get specific zone configuration by ID"""
        for zone in self.get_zones():
            if zone['id'] == zone_id:
                return zone
        return None
        
    def get_all_config(self) -> Dict:
        """Get complete configuration"""
        return {
            'yaml': self.config,
            'env': self.env_config
        }


if __name__ == "__main__":
    # Test configuration loading
    try:
        config = ConfigLoader()
        if config.validate():
            print("\n=== Configuration Loaded Successfully ===")
            print(f"Zones configured: {len(config.get_zones())}")
            print(f"Auto mode: {config.is_auto_mode()}")
            print(f"Dry run mode: {config.is_dry_run()}")
            print(f"\nZones:")
            for zone in config.get_zones():
                print(f"  - {zone['name']} (ID: {zone['id']}): {zone['base_duration']} min")
        else:
            print("Configuration validation failed")
    except Exception as e:
        print(f"Error loading configuration: {e}")

