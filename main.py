from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import httpx
import uvicorn

app = FastAPI(title="Get Location API", description="Get current latitude and longitude")

async def get_location_from_ipapi():
    url = "http://ip-api.com/json/"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()

async def get_location_from_ipinfo():
    url = "https://ipinfo.io/json"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()

async def get_location_from_ipwhois():
    url = "https://ipwhois.app/json/"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()

@app.get("/")
async def get_location(request: Request):
    # Try multiple API services
    apis = [
        get_location_from_ipapi,
        get_location_from_ipinfo,
        get_location_from_ipwhois
    ]
    
    for api_func in apis:
        try:
            data = await api_func()
            
            # Handle ip-api response
            if "status" in data:
                if data["status"] == "success":
                    return {
                        "latitude": data["lat"],
                        "longitude": data["lon"],
                        "city": data.get("city", "Unknown"),
                        "country": data.get("country", "Unknown"),
                        "ip": data.get("query", "Unknown")
                    }
            
            # Handle ipinfo response
            elif "loc" in data:
                lat, lon = data["loc"].split(",")
                return {
                    "latitude": float(lat),
                    "longitude": float(lon),
                    "city": data.get("city", "Unknown"),
                    "country": data.get("country", "Unknown"),
                    "ip": data.get("ip", "Unknown")
                }
            
            # Handle ipwhois response
            elif "latitude" in data and "longitude" in data:
                return {
                    "latitude": data["latitude"],
                    "longitude": data["longitude"],
                    "city": data.get("city", "Unknown"),
                    "country": data.get("country", "Unknown"),
                    "ip": data.get("ip", "Unknown")
                }
                
        except Exception as e:
            continue
    
    return JSONResponse(
        status_code=400,
        content={"error": "Failed to get location data from all APIs"}
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
