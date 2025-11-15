#!/usr/bin/env python3
"""
Weather Information CLI
A command-line tool to display weather information (using mock data).
"""

import sys
import random
from datetime import datetime, timedelta

class WeatherCLI:
    def __init__(self):
        # Mock weather data for different cities
        self.cities_data = {
            'new york': {'country': 'USA', 'timezone': -5},
            'london': {'country': 'UK', 'timezone': 0},
            'tokyo': {'country': 'Japan', 'timezone': 9},
            'paris': {'country': 'France', 'timezone': 1},
            'sydney': {'country': 'Australia', 'timezone': 10},
            'dubai': {'country': 'UAE', 'timezone': 4},
            'mumbai': {'country': 'India', 'timezone': 5.5},
            'toronto': {'country': 'Canada', 'timezone': -5},
            'berlin': {'country': 'Germany', 'timezone': 1},
            'moscow': {'country': 'Russia', 'timezone': 3},
        }
        
        self.conditions = [
            '☀️ Sunny', '⛅ Partly Cloudy', '☁️ Cloudy', 
            '🌧️ Rainy', '⛈️ Thunderstorm', '🌨️ Snowy', '🌫️ Foggy'
        ]

    def generate_weather(self, city):
        """Generate mock weather data for a city."""
        city_lower = city.lower()
        
        if city_lower not in self.cities_data:
            return None
        
        city_info = self.cities_data[city_lower]
        
        # Generate random weather data
        temperature = random.randint(-10, 35)
        feels_like = temperature + random.randint(-5, 5)
        condition = random.choice(self.conditions)
        humidity = random.randint(30, 90)
        wind_speed = random.randint(5, 40)
        pressure = random.randint(980, 1030)
        
        return {
            'city': city.title(),
            'country': city_info['country'],
            'temperature': temperature,
            'feels_like': feels_like,
            'condition': condition,
            'humidity': humidity,
            'wind_speed': wind_speed,
            'pressure': pressure,
            'timezone': city_info['timezone']
        }

    def display_current_weather(self, city):
        """Display current weather for a city."""
        weather = self.generate_weather(city)
        
        if not weather:
            print(f"✗ Error: City '{city}' not found.")
            print("\nAvailable cities:")
            for city_name in sorted(self.cities_data.keys()):
                print(f"  - {city_name.title()}")
            return

        print(f"\n{'=' * 60}")
        print(f"Current Weather in {weather['city']}, {weather['country']}")
        print(f"{'=' * 60}\n")
        print(f"Condition:     {weather['condition']}")
        print(f"Temperature:   {weather['temperature']}°C")
        print(f"Feels Like:    {weather['feels_like']}°C")
        print(f"Humidity:      {weather['humidity']}%")
        print(f"Wind Speed:    {weather['wind_speed']} km/h")
        print(f"Pressure:      {weather['pressure']} hPa")
        print(f"Last Updated:  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n{'=' * 60}\n")

    def display_forecast(self, city, days=5):
        """Display weather forecast for a city."""
        base_weather = self.generate_weather(city)
        
        if not base_weather:
            print(f"✗ Error: City '{city}' not found.")
            print("\nAvailable cities:")
            for city_name in sorted(self.cities_data.keys()):
                print(f"  - {city_name.title()}")
            return

        print(f"\n{'=' * 60}")
        print(f"{days}-Day Weather Forecast for {base_weather['city']}, {base_weather['country']}")
        print(f"{'=' * 60}\n")

        for i in range(days):
            date = datetime.now() + timedelta(days=i)
            temp = random.randint(-10, 35)
            condition = random.choice(self.conditions)
            
            day_label = "Today" if i == 0 else ("Tomorrow" if i == 1 else date.strftime('%A'))
            print(f"{day_label} ({date.strftime('%Y-%m-%d')})")
            print(f"  {condition}")
            print(f"  High: {temp + random.randint(0, 5)}°C  Low: {temp - random.randint(0, 5)}°C")
            print()

        print(f"{'=' * 60}\n")

    def list_cities(self):
        """List all available cities."""
        print(f"\n{'=' * 60}")
        print("Available Cities")
        print(f"{'=' * 60}\n")
        
        for city, info in sorted(self.cities_data.items()):
            print(f"  {city.title():20} {info['country']}")
        
        print(f"\n{'=' * 60}\n")

def print_help():
    """Print help message."""
    help_text = """
Weather Information CLI - Get weather information (Mock Data)

Usage:
    python weather.py current <city>     Show current weather for a city
    python weather.py forecast <city>    Show 5-day forecast for a city
    python weather.py forecast <city> <days>  Show forecast for specified days (1-7)
    python weather.py list               List all available cities
    python weather.py help               Show this help message

Examples:
    python weather.py current "New York"
    python weather.py forecast London
    python weather.py forecast Tokyo 7
    python weather.py list

Note: This CLI uses mock weather data for demonstration purposes.
      In a real application, you would integrate with a weather API.
    """
    print(help_text)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    cli = WeatherCLI()
    command = sys.argv[1].lower()

    if command == 'current':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a city name.")
            return
        city = ' '.join(sys.argv[2:])
        cli.display_current_weather(city)

    elif command == 'forecast':
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a city name.")
            return
        
        # Extract city name and days
        days = 5  # default
        args = sys.argv[2:]
        
        # Check if last argument is a number (days)
        try:
            if args[-1].isdigit():
                days = int(args[-1])
                days = max(1, min(days, 7))  # Limit between 1 and 7
                city = ' '.join(args[:-1])
            else:
                city = ' '.join(args)
        except:
            city = ' '.join(args)
        
        cli.display_forecast(city, days)

    elif command == 'list':
        cli.list_cities()

    elif command == 'help':
        print_help()

    else:
        print(f"✗ Unknown command: {command}")
        print_help()

if __name__ == '__main__':
    main()
