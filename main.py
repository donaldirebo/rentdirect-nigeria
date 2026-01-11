"""
RentDirect Nigeria - Backend API
Main application file
"""

from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="RentDirect Nigeria API",
    description="Connect property owners with renters directly",
    version="1.0.0"
)

@app.get("/")
def home():
    """Welcome endpoint"""
    return {
        "message": "Welcome to RentDirect Nigeria API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/properties")
def get_properties():
    """Get all available properties"""
    # Temporary data (will connect to database later)
    properties = [
        {
            "id": 1,
            "name": "Sunset Apartments",
            "city": "Lagos",
            "bedrooms": 2,
            "rent": 450000
        },
        {
            "id": 2,
            "name": "Ocean View",
            "city": "Lagos",
            "bedrooms": 3,
            "rent": 600000
        },
        {
            "id": 3,
            "name": "Downtown Loft",
            "city": "Abuja",
            "bedrooms": 1,
            "rent": 300000
        }
    ]
    return properties

@app.get("/health")
def health_check():
    return{
          "status": "healthy",
          "api": "running",
          "timestamp": "2026-01-07"
          }


#Question 1: Why can't the container see your /home/donald files?
#Your answer:this is because it does not run its own OS


#Question 2: Why did the container only have 4 processes while your host has 293?
Your answer: This is because the host has other application instaled in it while the container has only the docker image file that is light weght

#Question 3: In a DevOps role, why is container isolation important for security?
#Your answer: it is important for security because it does not get exposed to the entire application in the host and it will not be corrupt with any vireus in the host