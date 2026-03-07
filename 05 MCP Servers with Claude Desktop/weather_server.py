from fastmcp import FastMCP
import httpx

mcp = FastMCP("Weather Server 🌤️") 

@mcp.tool
async def get_weather(city: str) -> str:
    """Get current weather for a location"""
    # Simulate fetching weather data (replace with real API calls)
    url = f"https://wttr.in/{city}?format=j1"
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(url)
        data = response.json()
    
    current = data['current_condition'][0]

    return f"{current['temp_C']}°C, {current['weatherDesc'][0]['value']}"


@mcp.tool
async def get_forecast(city: str) -> str:
    """Get 3-day weather forecast for a location"""
    # Simulate fetching forecast data (replace with real API calls)
    url = f"https://wttr.in/{city}?format=j1"
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(url)
        data = response.json()
    
    forecast = data['weather'][:3]  # Get 3-day forecast
    forecast_str = "\n".join(
        f"{day['date']}: {day['avgtempC']}°C, {day['hourly'][4]['weatherDesc'][0]['value']}"
        for day in forecast
    )
    return forecast_str

if __name__ == "__main__":
    mcp.run(transport="stdio")
    # mcp.run(transport="streamable-http",port=8000)
