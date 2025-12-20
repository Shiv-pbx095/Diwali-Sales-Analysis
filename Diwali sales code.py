import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Data Loading and Initial Cleaning ---

# Load the dataset (using unicode_escape for potential encoding issues)
df = df = pd.read_csv('C:\\Users\\win 11\\Diwali Sales Data.csv', encoding='unicode_escape')

# Drop irrelevant columns 'Status' and 'unnamed1'
df.drop(columns=['Status', 'unnamed1'], inplace=True)

# Drop rows with missing 'Amount' 
df.dropna(subset=['Amount'], inplace=True)
 
# Convert 'Amount' to integer type
df['Amount'] = df['Amount'].astype(int)

# Clean 'State' column from unicode artifacts (like the one causing 'Andhra Pradesh')
df['State'] = df['State'].str.replace('Â\xa0', ' ', regex=False).str.replace('Â', '', regex=False).str.strip()
df['State'] = df['State'].str.replace(r'[^\w\s]', '', regex=True) # Remove other non-word/space chars

# Define a formatter for millions on the y-axis
def millions_formatter(x, pos):
    return f'{x / 1000000:.1f}M'

# Set visualization style
sns.set_style("whitegrid")

# --- 2. Visualization Code ---

# A. Top 10 States by Sales Amount
state_sales = df.groupby('State')['Amount'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x=state_sales.index, y=state_sales.values, palette="viridis")
plt.title('Top 10 States by Total Sales Amount')
plt.xlabel('State')
plt.ylabel('Total Sales Amount (in Millions)')
plt.xticks(rotation=45, ha='right')
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(millions_formatter))
plt.tight_layout()
plt.savefig('top_10_states_sales.png') 
plt.show() # Use plt.show() in an interactive environment like Colab/VS Code

# B. Sales Amount by Gender
gender_sales = df.groupby('Gender')['Amount'].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 7))
plt.pie(gender_sales, labels=gender_sales.index, autopct='%1.1f%%', startangle=90, colors=['skyblue', 'lightcoral'],
        wedgeprops={'edgecolor': 'black', 'linewidth': 1})
plt.title('Total Sales Amount by Gender')
plt.axis('equal') 
plt.tight_layout()
plt.savefig('sales_by_gender.png')
plt.show()

# C. Total Orders by Age Group (Stacked by Gender)
age_gender_orders = df.groupby(['Age Group', 'Gender'])['Orders'].sum().unstack(fill_value=0)
age_groups_order = ['0-17', '18-25', '26-35', '36-45', '46-50', '51-55', '55+']
age_gender_orders = age_gender_orders.reindex(age_groups_order, fill_value=0)
plt.figure(figsize=(10, 6))
age_gender_orders.plot(kind='bar', stacked=True, color=['lightcoral', 'skyblue'], ax=plt.gca())
plt.title('Total Orders by Age Group and Gender')
plt.xlabel('Age Group')
plt.ylabel('Total Orders')
plt.xticks(rotation=0)
plt.legend(title='Gender')
plt.tight_layout()
plt.savefig('orders_by_age_gender.png')
plt.show()

# D. Top 10 Product Categories by Sales Amount
category_sales = df.groupby('Product_Category')['Amount'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x=category_sales.index, y=category_sales.values, palette="magma")
plt.title('Top 10 Product Categories by Total Sales Amount')
plt.xlabel('Product Category')
plt.ylabel('Total Sales Amount (in Millions)')
plt.xticks(rotation=45, ha='right')
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(millions_formatter))
plt.tight_layout()
plt.savefig('top_10_category_sales.png')
plt.show()

# E. Total Sales by Occupation
occupation_sales = df.groupby('Occupation')['Amount'].sum().sort_values(ascending=False)
plt.figure(figsize=(12, 6))
sns.barplot(x=occupation_sales.index, y=occupation_sales.values, palette="rocket")
plt.title('Total Sales Amount by Occupation')
plt.xlabel('Occupation')
plt.ylabel('Total Sales Amount (in Millions)')
plt.xticks(rotation=45, ha='right')
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(millions_formatter))
plt.tight_layout()
plt.savefig('sales_by_occupation.png')
plt.show()

# F. Total Sales by Marital Status
marital_sales = df.groupby('Marital_Status')['Amount'].sum()
marital_sales.index = marital_sales.index.map({0: 'Unmarried', 1: 'Married'})
plt.figure(figsize=(7, 7))
plt.pie(marital_sales, labels=marital_sales.index, autopct='%1.1f%%', startangle=90, colors=['mediumseagreen', 'coral'],
        wedgeprops={'edgecolor': 'black', 'linewidth': 1})
plt.title('Total Sales Amount by Marital Status')
plt.axis('equal')
plt.tight_layout()
plt.savefig('sales_by_marital_status.png')
plt.show()