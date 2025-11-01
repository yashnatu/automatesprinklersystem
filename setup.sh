#!/bin/bash

echo "=================================="
echo "Smart Sprinkler System Setup"
echo "=================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    echo "Please install Python 3 and try again."
    exit 1
fi

echo "✓ Python 3 found"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo ""
    echo "Creating .env file..."
    echo "You need to configure your settings in .env file"
    echo ""
    
    # Get API key
    read -p "Enter your WeatherAPI key (get one free at https://www.weatherapi.com/): " api_key
    
    # Get location
    read -p "Enter your latitude (e.g., 37.7749): " latitude
    read -p "Enter your longitude (e.g., -122.4194): " longitude
    read -p "Enter your timezone (e.g., America/Los_Angeles): " timezone
    
    # Create .env file
    cat > .env << EOF
# Weather API Configuration
WEATHER_API_KEY=$api_key

# Location Settings
LATITUDE=$latitude
LONGITUDE=$longitude
TIMEZONE=$timezone

# Sprinkler Settings
ENABLE_AUTO_MODE=true
DRY_RUN_MODE=true
EOF
    
    echo "✓ .env file created"
else
    echo "✓ .env file already exists"
fi

# Create data directory
mkdir -p data
echo "✓ Data directory created"

echo ""
echo "=================================="
echo "Setup Complete! 🎉"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Review and edit config.yaml to configure your zones"
echo "2. Run the system test: python3 main.py test"
echo "3. Start the system: python3 main.py"
echo ""
echo "The web dashboard will be available at http://localhost:5000"
echo ""

