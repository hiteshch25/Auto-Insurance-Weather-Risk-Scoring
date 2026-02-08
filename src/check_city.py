import pandas as pd
import os

# 1. Define the path to your file (relative to the project root)
file_path = 'data/raw/US_Accidents_March23.csv'

# Check if file exists first to avoid confusion
if not os.path.exists(file_path):
    print(f"❌ Error: Could not find file at {file_path}")
    print("Make sure you are running this from the main 'Auto-Insurance...' folder, not inside 'src'")
else:
    print("✅ File found! Loading data... (this might take 10-20 seconds)")
    
    # 2. Load just the City column
    df = pd.read_csv(file_path, usecols=['City', 'State'])

    # 3. Print the Top 5 Cities
    print("\n🏆 Top 5 Cities with the most accidents:")
    print(df['City'].value_counts().head(5))