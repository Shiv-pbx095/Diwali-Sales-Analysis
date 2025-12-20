import pandas as pd

# Load the dataset and perform necessary cleaning steps
df =  pd.read_csv('C:\\Users\\win 11\\Diwali Sales Data.csv', encoding='unicode_escape')
df.drop(columns=['Status', 'unnamed1'], inplace=True)
df.dropna(subset=['Amount'], inplace=True)
df['Amount'] = df['Amount'].astype(int)

# Calculate the total sales by summing the 'Amount' column
total_sales = df['Amount'].sum()

print(f"Total Sales Amount: {total_sales}")