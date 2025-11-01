"""
Weather Service Module
Fetches and processes real-time weather data from WeatherAPI
"""

import requests
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WeatherService:
    """Handles weather data fetching and processing"""
    
    def __init__(self, api_key: str, latitude: float, longitude: float):
        self.api_key = api_key
        self.latitude = latitude
        self.longitude = longitude
        self.base_url = "http://api.weatherapi.com/v1"
        self.location = f"{latitude},{longitude}"
        
    def get_current_weather(self) -> Optional[Dict]:
        """Fetch current weather conditions"""
        try:
            url = f"{self.base_url}/current.json"
            params = {
                'key': self.api_key,
                'q': self.location,
                'aqi': 'no'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            current = data['current']
            
            return {
                'temperature': current['temp_c'],
                'feels_like': current['feelslike_c'],
                'humidity': current['humidity'],
                'pressure': current['pressure_mb'],
                'wind_speed': current['wind_kph'] / 3.6,  # Convert kph to m/s
                'wind_direction': current['wind_degree'],
                'clouds': current['cloud'],
                'description': current['condition']['text'],
                'icon': current['condition']['icon'],
                'rain_1h': current['precip_mm'],  # Last hour precipitation
                'rain_3h': current['precip_mm'],  # WeatherAPI gives hourly, so approximate
                'timestamp': datetime.now().isoformat()
            }
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching current weather: {e}")
            return None
        except (KeyError, ValueError) as e:
            logger.error(f"Error parsing weather data: {e}")
            return None
            
    def get_forecast(self, hours: int = 48) -> Optional[List[Dict]]:
        """Fetch weather forecast for next N hours"""
        try:
            # WeatherAPI provides up to 3 days forecast
            days = min(3, (hours // 24) + 1)
            
            url = f"{self.base_url}/forecast.json"
            params = {
                'key': self.api_key,
                'q': self.location,
                'days': days,
                'aqi': 'no',
                'alerts': 'no'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            forecasts = []
            for day in data['forecast']['forecastday']:
                for hour in day['hour']:
                    # Parse the datetime
                    forecast_time = datetime.strptime(hour['time'], '%Y-%m-%d %H:%M')
                    
                    # Only include forecasts within requested hours
                    if forecast_time > datetime.now():
                        forecasts.append({
                            'timestamp': int(forecast_time.timestamp()),
                            'datetime': forecast_time.isoformat(),
                            'temperature': hour['temp_c'],
                            'humidity': hour['humidity'],
                            'wind_speed': hour['wind_kph'] / 3.6,  # Convert to m/s
                            'clouds': hour['cloud'],
                            'rain_probability': hour['chance_of_rain'],
                            'rain_volume': hour['precip_mm'],
                            'description': hour['condition']['text']
                        })
                        
                        if len(forecasts) >= hours:
                            break
                            
                if len(forecasts) >= hours:
                    break
                
            return forecasts[:hours]
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching forecast: {e}")
            return None
        except (KeyError, ValueError) as e:
            logger.error(f"Error parsing forecast data: {e}")
            return None
            
    def get_historical_precipitation(self, hours: int = 24) -> float:
        """
        Get total precipitation in the last N hours
        WeatherAPI free tier provides current precipitation data.
        For more accurate historical data, consider tracking locally.
        """
        current = self.get_current_weather()
        if current:
            # Return recent rain from current weather (last hour)
            return current.get('rain_1h', 0)
        return 0.0
        
    def calculate_evapotranspiration(self, weather_data: Dict) -> float:
        """
        Calculate reference evapotranspiration (ET0) using simplified Penman-Monteith
        This is a simplified version - for production, consider using full FAO-56 method
        
        Returns: ET0 in mm/day
        """
        temp = weather_data['temperature']
        humidity = weather_data['humidity']
        wind_speed = weather_data['wind_speed']
        
        # Simplified ET calculation
        # Full implementation would use solar radiation, day of year, etc.
        vapor_pressure_deficit = self._calculate_vpd(temp, humidity)
        
        # Simplified formula (real ET0 is more complex)
        et0 = (0.408 * vapor_pressure_deficit * (temp + 17.8)) / (temp + 237.3)
        et0 += (wind_speed * 0.15)
        
        return max(0, et0)
        
    def _calculate_vpd(self, temperature: float, humidity: float) -> float:
        """Calculate Vapor Pressure Deficit"""
        # Saturation vapor pressure (kPa)
        svp = 0.6108 * (17.27 * temperature / (temperature + 237.3))
        # Actual vapor pressure
        avp = svp * (humidity / 100)
        # VPD
        return svp - avp
        
    def get_weather_summary(self) -> Dict:
        """Get comprehensive weather summary for decision making"""
        current = self.get_current_weather()
        forecast = self.get_forecast(24)
        
        if not current or not forecast:
            logger.warning("Failed to fetch complete weather data")
            return {
                'available': False,
                'timestamp': datetime.now().isoformat()
            }
            
        # Calculate average forecast conditions
        avg_rain_prob = sum(f['rain_probability'] for f in forecast) / len(forecast)
        total_forecast_rain = sum(f['rain_volume'] for f in forecast)
        
        # Calculate ET
        et0 = self.calculate_evapotranspiration(current)
        
        return {
            'available': True,
            'timestamp': current['timestamp'],
            'current': {
                'temperature': current['temperature'],
                'humidity': current['humidity'],
                'wind_speed': current['wind_speed'],
                'description': current['description'],
                'recent_rain': current['rain_1h']
            },
            'forecast': {
                'avg_rain_probability': avg_rain_prob,
                'total_rain_expected': total_forecast_rain,
                'next_24h': forecast
            },
            'et0': et0,
            'conditions_favorable': self._are_conditions_favorable(current, forecast)
        }
        
    def _are_conditions_favorable(self, current: Dict, forecast: List[Dict]) -> bool:
        """Quick check if current conditions are favorable for watering"""
        # Not favorable if currently raining
        if current['rain_1h'] > 0.5:
            return False
            
        # Not favorable if high chance of rain in next 12 hours
        next_12h = forecast[:12]  # First 12 hours (hourly data)
        if any(f['rain_probability'] > 70 for f in next_12h):
            return False
            
        # Not favorable if too windy
        if current['wind_speed'] > 8:
            return False
            
        return True


if __name__ == "__main__":
    # Test the weather service
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('WEATHER_API_KEY')
    lat = float(os.getenv('LATITUDE', 37.7749))
    lon = float(os.getenv('LONGITUDE', -122.4194))
    
    if not api_key or api_key == 'your_api_key_here':
        print("Please set WEATHER_API_KEY in .env file")
        print("Get your free API key at: https://www.weatherapi.com/")
        exit(1)
        
    service = WeatherService(api_key, lat, lon)
    summary = service.get_weather_summary()
    
    if summary['available']:
        print("\n=== Weather Summary ===")
        print(f"Temperature: {summary['current']['temperature']}°C")
        print(f"Humidity: {summary['current']['humidity']}%")
        print(f"Wind Speed: {summary['current']['wind_speed']:.1f} m/s")
        print(f"Description: {summary['current']['description']}")
        print(f"Recent Rain: {summary['current']['recent_rain']:.1f} mm")
        print(f"Avg Rain Probability (24h): {summary['forecast']['avg_rain_probability']:.1f}%")
        print(f"ET0: {summary['et0']:.2f} mm/day")
        print(f"Conditions Favorable: {summary['conditions_favorable']}")
    else:
        print("Weather data unavailable")

