"""
RentDirect Nigeria - Backend API
Now with PostgreSQL database connection
"""

from fastapi import FastAPI, HTTPException
import psycopg2
from psycopg2.extras import RealDictCursor
import os

# Database configuration from environment variables
DB_CONFIG = {
    "host": os.getenv("DATABASE_HOST", "localhost"),
    "port": os.getenv("DATABASE_PORT", "5432"),
    "database": os.getenv("DATABASE_NAME", "rentdirect"),
    "user": os.getenv("DATABASE_USER", "donald"),
    "password": os.getenv("DATABASE_PASSWORD", "devops2024")
}

app = FastAPI(
    title="RentDirect Nigeria API",
    description="Backend with PostgreSQL",
    version="2.0.0"
)

def get_db_connection():
    """Get database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)
        return conn
    except psycopg2.Error as e:
        print(f"Database error: {e}")
        return None

@app.get("/")
def home():
    return {
        "message": "Welcome to RentDirect Nigeria API",
        "version": "2.0.0"
    }

@app.get("/health")
def health_check():
    conn = get_db_connection()
    db_status = "connected" if conn else "disconnected"
    if conn:
        conn.close()
    
    return {
        "status": "healthy",
        "database": db_status
    }

@app.get("/properties")
def get_properties():
    """Get properties from database"""
    conn = get_db_connection()
    
    if not conn:
        raise HTTPException(status_code=500, detail="Database unavailable")
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, city, bedrooms, rent FROM properties ORDER BY id")
        properties = cursor.fetchall()
        cursor.close()
        conn.close()
        return properties
    except psycopg2.Error as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=str(e))