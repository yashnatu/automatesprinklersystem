"""
Web Dashboard Module
Provides web interface for monitoring and controlling the sprinkler system
"""

from flask import Flask, render_template, jsonify, request
import os
import json
import requests
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SprinklerWebApp:
    """Flask web application for sprinkler system"""
    
    def __init__(self, config_loader, weather_service, optimizer, scheduler, data_logger):
        self.app = Flask(__name__)
        self.config_loader = config_loader
        self.weather_service = weather_service
        self.optimizer = optimizer
        self.scheduler = scheduler
        self.data_logger = data_logger
        
        self._setup_routes()
        
    def _setup_routes(self):
        """Set up Flask routes"""
        
        @self.app.route('/')
        def index():
            """Main dashboard page"""
            return render_template('dashboard.html')
            
        @self.app.route('/api/status')
        def status():
            """Get system status"""
            weather = self.weather_service.get_weather_summary()
            stats = self.data_logger.calculate_statistics(30)
            
            return jsonify({
                'timestamp': datetime.now().isoformat(),
                'system': {
                    'auto_mode': self.config_loader.is_auto_mode(),
                    'dry_run': self.config_loader.is_dry_run(),
                    'scheduler_running': self.scheduler.running
                },
                'weather': weather if weather['available'] else {'available': False},
                'statistics': stats
            })
            
        @self.app.route('/api/zones')
        def get_zones():
            """Get all zones configuration and status"""
            zones = self.config_loader.get_zones()
            zones_data = []
            
            for zone in zones:
                zone_stats = self.data_logger.get_zone_statistics(zone['id'], 7)
                next_run = self.scheduler.get_zone_next_run(zone['id'])
                
                zones_data.append({
                    'id': zone['id'],
                    'name': zone['name'],
                    'base_duration': zone['base_duration'],
                    'soil_type': zone.get('soil_type', 'unknown'),
                    'plant_type': zone.get('plant_type', 'unknown'),
                    'schedule': zone.get('schedule', []),
                    'stats': zone_stats,
                    'next_run': next_run
                })
                
            return jsonify({'zones': zones_data})
            
        @self.app.route('/api/zone/<int:zone_id>')
        def get_zone(zone_id):
            """Get specific zone details"""
            zone = self.config_loader.get_zone_by_id(zone_id)
            if not zone:
                return jsonify({'error': 'Zone not found'}), 404
                
            history = self.data_logger.get_zone_history(zone_id, 20)
            stats = self.data_logger.get_zone_statistics(zone_id, 30)
            
            return jsonify({
                'zone': zone,
                'history': history,
                'statistics': stats
            })
            
        @self.app.route('/api/weather')
        def get_weather():
            """Get current weather data"""
            weather = self.weather_service.get_weather_summary()
            return jsonify(weather)
            
        @self.app.route('/api/forecast')
        def get_forecast():
            """Get weather forecast"""
            forecast = self.weather_service.get_forecast(48)
            return jsonify({'forecast': forecast if forecast else []})
            
        @self.app.route('/api/water/<int:zone_id>', methods=['POST'])
        def manual_water(zone_id):
            """Manually trigger watering for a zone"""
            zone = self.config_loader.get_zone_by_id(zone_id)
            if not zone:
                return jsonify({'error': 'Zone not found'}), 404
                
            # Get optional duration from request
            data = request.get_json() or {}
            duration = data.get('duration')
            
            try:
                self.scheduler.trigger_manual_watering(zone_id)
                return jsonify({
                    'success': True,
                    'message': f'Manual watering triggered for {zone["name"]}'
                })
            except Exception as e:
                logger.error(f"Error triggering manual watering: {e}")
                return jsonify({'error': str(e)}), 500
                
        @self.app.route('/api/skip/<int:zone_id>', methods=['POST'])
        def skip_watering(zone_id):
            """Skip next scheduled watering for a zone"""
            zone = self.config_loader.get_zone_by_id(zone_id)
            if not zone:
                return jsonify({'error': 'Zone not found'}), 404
                
            try:
                self.scheduler.skip_next_watering(zone_id)
                return jsonify({
                    'success': True,
                    'message': f'Next watering skipped for {zone["name"]}'
                })
            except Exception as e:
                return jsonify({'error': str(e)}), 500
                
        @self.app.route('/api/statistics')
        def get_statistics():
            """Get detailed statistics"""
            stats_7 = self.data_logger.calculate_statistics(7)
            stats_30 = self.data_logger.calculate_statistics(30)
            
            return jsonify({
                'last_7_days': stats_7,
                'last_30_days': stats_30
            })
            
        @self.app.route('/api/events')
        def get_events():
            """Get recent watering events"""
            limit = request.args.get('limit', 50, type=int)
            events = self.data_logger.get_recent_events(limit)
            return jsonify({'events': events})
            
        @self.app.route('/api/check/<int:zone_id>')
        def check_zone(zone_id):
            """Check if a zone should water right now"""
            zone = self.config_loader.get_zone_by_id(zone_id)
            if not zone:
                return jsonify({'error': 'Zone not found'}), 404
                
            weather = self.weather_service.get_weather_summary()
            should_water, reason, adjustment = self.optimizer.should_water(zone, weather)
            duration = self.optimizer.calculate_optimal_duration(zone, adjustment)
            
            return jsonify({
                'zone_id': zone_id,
                'zone_name': zone['name'],
                'should_water': should_water,
                'reason': reason,
                'adjustment': adjustment,
                'recommended_duration': duration,
                'base_duration': zone['base_duration']
            })
            
        @self.app.route('/api/system/toggle-auto-mode', methods=['POST'])
        def toggle_auto_mode():
            """Toggle automatic scheduling on/off"""
            try:
                data = request.get_json() or {}
                enable = data.get('enable', not self.config_loader.env_config['auto_mode'])
                
                # Update the runtime configuration
                self.config_loader.env_config['auto_mode'] = enable
                
                if enable:
                    if not self.scheduler.running:
                        self.scheduler.start()
                    message = "Automatic mode enabled"
                else:
                    if self.scheduler.running:
                        self.scheduler.stop()
                    message = "Automatic mode disabled - manual control only"
                    
                logger.info(message)
                return jsonify({
                    'success': True,
                    'message': message,
                    'auto_mode': enable
                })
            except Exception as e:
                logger.error(f"Error toggling auto mode: {e}")
                return jsonify({'error': str(e)}), 500
                
        @self.app.route('/api/system/toggle-dry-run', methods=['POST'])
        def toggle_dry_run():
            """Toggle dry-run mode on/off"""
            try:
                data = request.get_json() or {}
                enable = data.get('enable', not self.config_loader.env_config['dry_run'])
                
                # Update the runtime configuration
                self.config_loader.env_config['dry_run'] = enable
                
                # Note: For the executor to pick this up, it would need to check config dynamically
                # This is a runtime toggle - doesn't persist to .env
                message = f"{'Dry-run' if enable else 'Live'} mode enabled"
                if enable:
                    message += " - No actual watering will occur"
                else:
                    message += " - ⚠️ System will control real sprinklers!"
                    
                logger.warning(message)
                return jsonify({
                    'success': True,
                    'message': message,
                    'dry_run': enable
                })
            except Exception as e:
                logger.error(f"Error toggling dry-run mode: {e}")
                return jsonify({'error': str(e)}), 500
                
        @self.app.route('/api/system/toggle-scheduler', methods=['POST'])
        def toggle_scheduler():
            """Toggle scheduler running state"""
            try:
                data = request.get_json() or {}
                enable = data.get('enable', not self.scheduler.running)
                
                if enable:
                    if not self.scheduler.running:
                        self.scheduler.start()
                        message = "Scheduler started"
                    else:
                        message = "Scheduler already running"
                else:
                    if self.scheduler.running:
                        self.scheduler.stop()
                        message = "Scheduler stopped - no automatic watering"
                    else:
                        message = "Scheduler already stopped"
                        
                logger.info(message)
                return jsonify({
                    'success': True,
                    'message': message,
                    'scheduler_running': self.scheduler.running
                })
            except Exception as e:
                logger.error(f"Error toggling scheduler: {e}")
                return jsonify({'error': str(e)}), 500
                
        @self.app.route('/api/map/zones', methods=['GET'])
        def get_zone_coordinates():
            """Get zone coordinates for map display"""
            zones = config.get('zones', [])
            
            # Load coordinates from separate file if exists
            coords_file = 'data/zone_coordinates.json'
            coordinates_map = {}
            
            if os.path.exists(coords_file):
                try:
                    with open(coords_file, 'r') as f:
                        coordinates_map = json.load(f)
                except Exception as e:
                    logger.error(f"Error loading zone coordinates: {e}")
            
            # Combine zone data with coordinates
            result = []
            for zone in zones:
                zone_data = {
                    'id': zone['id'],
                    'name': zone['name'],
                    'plant_type': zone.get('plant_type', 'Unknown'),
                    'soil_type': zone.get('soil_type', 'Unknown'),
                    'base_duration': zone.get('base_duration', 0),
                    'coordinates': coordinates_map.get(str(zone['id']), [])
                }
                result.append(zone_data)
            
            return jsonify(result)
        
        @self.app.route('/api/map/zones', methods=['POST'])
        def save_zone_coordinates():
            """Save zone coordinates from map"""
            try:
                data = request.json
                zones = data.get('zones', [])
                
                # Create coordinates mapping
                coordinates_map = {}
                for zone in zones:
                    zone_id = str(zone['zone_id'])
                    coordinates_map[zone_id] = zone['coordinates']
                
                # Save to file
                coords_file = 'data/zone_coordinates.json'
                os.makedirs('data', exist_ok=True)
                
                with open(coords_file, 'w') as f:
                    json.dump(coordinates_map, f, indent=2)
                
                logger.info(f"Saved coordinates for {len(zones)} zones")
                return jsonify({
                    'success': True,
                    'message': f'Saved coordinates for {len(zones)} zones'
                })
                
            except Exception as e:
                logger.error(f"Error saving zone coordinates: {e}")
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500
                
        @self.app.route('/api/location', methods=['GET'])
        def get_location():
            """Get current location settings"""
            location_file = 'data/location_settings.json'
            
            # Default location from config
            default_location = {
                'type': 'config',  # 'config', 'gps', or 'custom'
                'latitude': self.config_loader.env_config.get('latitude', 37.7749),
                'longitude': self.config_loader.env_config.get('longitude', -122.4194),
                'address': None
            }
            
            if os.path.exists(location_file):
                try:
                    with open(location_file, 'r') as f:
                        saved_location = json.load(f)
                        return jsonify(saved_location)
                except Exception as e:
                    logger.error(f"Error loading location settings: {e}")
            
            return jsonify(default_location)
        
        @self.app.route('/api/location', methods=['POST'])
        def save_location():
            """Save location settings and update weather service"""
            try:
                data = request.json
                location_type = data.get('type')  # 'gps' or 'custom'
                latitude = data.get('latitude')
                longitude = data.get('longitude')
                address = data.get('address')
                
                if not latitude or not longitude:
                    return jsonify({'error': 'Latitude and longitude required'}), 400
                
                location_data = {
                    'type': location_type,
                    'latitude': latitude,
                    'longitude': longitude,
                    'address': address,
                    'updated_at': datetime.now().isoformat()
                }
                
                # Save to file
                location_file = 'data/location_settings.json'
                os.makedirs('data', exist_ok=True)
                
                with open(location_file, 'w') as f:
                    json.dump(location_data, f, indent=2)
                
                # Update weather service with new location
                self.weather_service.latitude = latitude
                self.weather_service.longitude = longitude
                self.weather_service.location = f"{latitude},{longitude}"
                
                logger.info(f"Location updated to: {latitude}, {longitude} ({location_type})")
                
                return jsonify({
                    'success': True,
                    'message': f'Location updated successfully',
                    'location': location_data
                })
                
            except Exception as e:
                logger.error(f"Error saving location: {e}")
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500
        
        @self.app.route('/api/geocode', methods=['POST'])
        def geocode_address():
            """Convert address to coordinates using geocoding"""
            try:
                data = request.json
                address = data.get('address')
                
                if not address:
                    return jsonify({'error': 'Address required'}), 400
                
                # Use OpenStreetMap Nominatim for geocoding (free, no API key)
                url = 'https://nominatim.openstreetmap.org/search'
                params = {
                    'q': address,
                    'format': 'json',
                    'limit': 1
                }
                headers = {
                    'User-Agent': 'SmartSprinklerSystem/1.0'
                }
                
                response = requests.get(url, params=params, headers=headers, timeout=10)
                response.raise_for_status()
                results = response.json()
                
                if not results:
                    return jsonify({
                        'success': False,
                        'error': 'Address not found'
                    }), 404
                
                result = results[0]
                return jsonify({
                    'success': True,
                    'latitude': float(result['lat']),
                    'longitude': float(result['lon']),
                    'display_name': result['display_name']
                })
                
            except Exception as e:
                logger.error(f"Error geocoding address: {e}")
                return jsonify({
                    'success': False,
                    'error': str(e)
                }), 500
            
    def run(self, host='0.0.0.0', port=5000, debug=False):
        """Run the Flask application"""
        logger.info(f"Starting web dashboard on http://{host}:{port}")
        self.app.run(host=host, port=port, debug=debug, threaded=True)
        
    def run_threaded(self, host='0.0.0.0', port=5000):
        """Run Flask in a separate thread"""
        import threading
        
        def run_app():
            self.app.run(host=host, port=port, debug=False, threaded=True, use_reloader=False)
            
        thread = threading.Thread(target=run_app, daemon=True)
        thread.start()
        logger.info(f"Web dashboard started on http://{host}:{port}")
        return thread


if __name__ == "__main__":
    print("This module should be run through main.py")


