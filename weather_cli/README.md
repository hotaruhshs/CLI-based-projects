# Weather Information CLI

A command-line tool to display weather information for various cities around the world.

**Note**: This CLI uses mock data for demonstration purposes. In a real application, you would integrate with a weather API like OpenWeatherMap or WeatherAPI.

## Features

- Display current weather for a city
- Show 5-day weather forecast
- List all available cities
- Clean and formatted output

## Usage

```bash
# Show current weather
python weather.py current "New York"
python weather.py current London

# Show 5-day forecast
python weather.py forecast Tokyo

# Show forecast for specific number of days (1-7)
python weather.py forecast Paris 7

# List all available cities
python weather.py list

# Show help
python weather.py help
```

## Available Cities

- New York (USA)
- London (UK)
- Tokyo (Japan)
- Paris (France)
- Sydney (Australia)
- Dubai (UAE)
- Mumbai (India)
- Toronto (Canada)
- Berlin (Germany)
- Moscow (Russia)

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Future Enhancements

To use real weather data, you can integrate with:
- OpenWeatherMap API
- WeatherAPI
- AccuWeather API
