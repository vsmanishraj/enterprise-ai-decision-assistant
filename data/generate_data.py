
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_sales_data(num_records=1000):
    """
    Generates a synthetic enterprise sales dataset.
    """
    np.random.seed(42)
    random.seed(42)

    sectors = ['Technology', 'Finance', 'Healthcare', 'Retail', 'Manufacturing']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'MEA']
    
    # Base date
    start_date = datetime(2023, 1, 1)
    
    data = []
    
    for i in range(num_records):
        date = start_date + timedelta(days=np.random.randint(0, 365*2))
        sector = random.choice(sectors)
        region = random.choice(regions)
        
        # Feature Generation with some realistic correlations
        employee_count = np.random.randint(50, 5000)
        
        # AdSpend correlates somewhat with company size (employees)
        ad_spend = np.random.uniform(1000, 50000) + (employee_count * 10)
        
        # Seasonality Index (random float 0.8 - 1.2)
        seasonality_index = np.random.uniform(0.8, 1.2)
        
        # Previous sales (random base + some persistence)
        previous_sales = np.random.uniform(10000, 500000)
        
        # Calculate target: Sales Revenue
        # Base revenue + dependency on features + noise
        noise = np.random.normal(0, 5000)
        sales_revenue = (
            (previous_sales * 0.8) + 
            (ad_spend * 2.5) + 
            (employee_count * 50) 
        ) * seasonality_index + noise
        
        # Ensure non-negative
        sales_revenue = max(sales_revenue, 10000)
        
        data.append({
            'Date': date,
            'Region': region,
            'Sector': sector,
            'EmployeeCount': employee_count,
            'AdSpend': round(ad_spend, 2),
            'SeasonalityIndex': round(seasonality_index, 2),
            'PreviousSales': round(previous_sales, 2),
            'SalesRevenue': round(sales_revenue, 2)
        })
        
    df = pd.DataFrame(data)
    
    # Save to CSV
    output_path = 'data/enterprise_sales.csv'
    df.to_csv(output_path, index=False)
    print(f"Successfully generated {num_records} records at {output_path}")
    return df

if __name__ == "__main__":
    generate_sales_data(2000)
