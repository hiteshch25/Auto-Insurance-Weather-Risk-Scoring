import pandas as pd
import sqlite3
import requests
import time
import os

# --- CONFIGURATION ---
TARGET_CITY = 'Miami'
TARGET_STATE = 'FL'
SAMPLE_SIZE = 500  # Start small (100 rows) to test. Increase to 500 later.
DB_NAME = 'data/processed/insurance_risk.db'
CSV_PATH = 'data/raw/US_Accidents_March23.csv'

def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df
def extract_data():
    """Loads CSV, filters for Miami, and returns a clean DataFrame."""
    print(f"📂 Loading data from {CSV_PATH}...")
    
    # Load only necessary columns
    df = pd.read_csv(CSV_PATH, usecols=['ID', 'Severity', 'Start_Time', 'Start_Lat', 'Start_Lng', 'City', 'State'])
    
    # Filter for Target City
    city_df = df[(df['City'] == TARGET_CITY) & (df['State'] == TARGET_STATE)].copy()
    
    # Convert Start_Time to datetime
    city_df['Start_Time'] = pd.to_datetime(city_df['Start_Time'], errors='coerce')
    
    # --- THE FIX IS HERE ---
    # Remove rows where Start_Time is missing (NaT)
    initial_count = len(city_df)
    city_df = city_df.dropna(subset=['Start_Time'])
    dropped_count = initial_count - len(city_df)
    
    print(f"✅ Found {len(city_df)} valid accidents in {TARGET_CITY} (Dropped {dropped_count} bad records).")
    return city_df

def fetch_weather(lat, lng, date_str, hour):
    """Fetches historical weather for a specific location and time."""
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": lat,
        "longitude": lng,
        "start_date": date_str,
        "end_date": date_str,
        "hourly": "precipitation,visibility",
        "timezone": "auto"
    }
    
    try:
        r = requests.get(url, params=params)
        if r.status_code == 200:
            data = r.json()
            # The API returns 24 hours of data. We need specifically the crash hour.
            # Handle cases where 'hour' might be out of bounds (rare but possible)
            if 0 <= hour < 24:
                return {
                    "Precipitation_mm": data['hourly']['precipitation'][hour],
                    "Visibility_m": data['hourly']['visibility'][hour]
                }
    except Exception as e:
        print(f"⚠️ API Error: {e}")
    
    return None

def run_pipeline():
    # 1. GET DATA
    df = extract_data()
    
    # 2. SAMPLE DATA (Crucial step to avoid waiting 5 hours)
    # We take a random sample of SAMPLE_SIZE rows to fetch weather for.
    sample_df = df.sample(n=SAMPLE_SIZE, random_state=42).copy()
    print(f"🔄 Fetching weather for {SAMPLE_SIZE} random accidents... (This will take ~1 minute)")

    weather_results = []
    
    for index, row in sample_df.iterrows():
        # Prepare params
        crash_date = row['Start_Time'].strftime('%Y-%m-%d')
        crash_hour = row['Start_Time'].hour
        
        # Call API
        weather = fetch_weather(row['Start_Lat'], row['Start_Lng'], crash_date, crash_hour)
        
        if weather:
            weather_results.append({
                "ID": row['ID'],
                "Precipitation_mm": weather['Precipitation_mm'],
                "Visibility_m": weather['Visibility_m']
            })
        
        # Be polite to the API (Sleep 0.2 seconds)
        time.sleep(0.2)

    # 3. MERGE
    weather_df = pd.DataFrame(weather_results)
    final_df = pd.merge(sample_df, weather_df, on='ID', how='inner')
    
    # 4. LOAD TO SQL
    # Ensure the directory exists
    os.makedirs('data/processed', exist_ok=True)
    
    conn = sqlite3.connect(DB_NAME)
    final_df.to_sql('master_risk_table', conn, if_exists='replace', index=False)
    conn.close()
    
    print(f"\n🚀 Success! Processed {len(final_df)} records.")
    print(f"💾 Database saved to: {DB_NAME}")
    print("Run 'src/analysis.py' next to see the results!")

if __name__ == "__main__":
    run_pipeline()