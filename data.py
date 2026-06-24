import pandas as pd
from faker import Faker
import random
from datetime import datetime

fake = Faker()

# Define constraints
num_records = 200000
categories = ['Electronics', 'Home Appliances', 'Clothing', 'Books', 'Toys', 'Beauty']

# Generate the data in batches for performance
data = []
for i in range(1, num_records + 1):
    created_at = fake.date_time_this_year()
    updated_at = fake.date_time_between_dates(datetime_start=created_at)
    
    data.append({
        'id': i,
        'product_name': f"{fake.word().capitalize()} {fake.word().capitalize()}",
        'category': random.choice(categories),
        'price': round(random.uniform(5.99, 1299.99), 2),
        'updated_at': updated_at.strftime('%Y-%m-%d %H:%M:%S'),
        'created_at': created_at.strftime('%Y-%m-%d %H:%M:%S')
    })

# Convert to DataFrame
df = pd.DataFrame(data)

# Export to CSV
df.to_csv('products_dataset.csv', index=False)
print(f"Successfully generated {num_records} records!")