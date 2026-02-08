import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- CONFIGURATION ---
DB_NAME = 'data/processed/insurance_risk.db'
IMAGE_PATH = 'visuals/risk_chart.png'

def analyze_risk():
    # 1. CONNECT TO DB
    if not os.path.exists(DB_NAME):
        print("❌ Error: Database not found! Run etl_pipeline.py first.")
        return

    conn = sqlite3.connect(DB_NAME)
    
    # 2. SQL QUERY (The "Novelty")
    # We categorize rain into 'Clear', 'Light Rain', 'Heavy Rain'
    query = """
    SELECT 
        CASE 
            WHEN Precipitation_mm = 0 THEN 'Clear Conditions'
            WHEN Precipitation_mm > 0 AND Precipitation_mm < 2.5 THEN 'Light Rain (Drizzle)'
            ELSE 'Heavy Rain / Storm'
        END as Weather_Condition,
        COUNT(ID) as Accident_Count,
        AVG(Visibility_m) as Avg_Visibility
    FROM master_risk_table
    GROUP BY Weather_Condition
    ORDER BY Accident_Count DESC
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    
    print("\n📊 ANALYSIS RESULTS:")
    print(df)
    
    # 3. VISUALIZATION
    # Create the 'visuals' folder if it doesn't exist
    os.makedirs('visuals', exist_ok=True)
    
    plt.figure(figsize=(10, 6))
    
    # Create Bar Chart
    sns.set_theme(style="whitegrid")
    barplot = sns.barplot(data=df, x='Weather_Condition', y='Accident_Count', palette='viridis')
    
    # Add Labels
    plt.title('Accident Frequency by Weather Condition (Miami Sample)', fontsize=15, fontweight='bold')
    plt.xlabel('Weather Condition', fontsize=12)
    plt.ylabel('Number of Accidents', fontsize=12)
    plt.bar_label(barplot.containers[0]) # Show numbers on top of bars
    
    # Save Image
    plt.savefig(IMAGE_PATH, dpi=300, bbox_inches='tight')
    print(f"\n✅ Chart saved to: {IMAGE_PATH}")
    print("Open the 'visuals' folder to see your finding!")

if __name__ == "__main__":
    analyze_risk()