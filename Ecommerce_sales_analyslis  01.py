#============================================================
# Project Name :Ecommerce Sales Analysis
# Description  :Analysis of Ecommerce Sales Data
#                using python - pandas, Numpy, Matplotlib
# Tool Used    : VS Code + python
# Database     : Ecommerce sales.csv
# Author       : PRASHANT KURANAD
# =============================================================


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("libraries imported successfully")

# Load Data
import pandas as pd
df= pd.read_csv("C:/Users/PRASHANT/Downloads/ecommerce_sales_practice_dataset.csv")

# Show First 10 rows.
print(df.head(10))

# Show Shape- how many row and columns
print(df.shape)

# Dataset information
print(df.info())

# Columns names
print(df.columns)

# missing values
print(df.isnull().sum())

# Total Sales and Total Profit
print("Total Sales:", df['Sales'].sum())
print("Total Profit:", df['Profit'].sum())

# Order_id with Customer_name
print(df[['Order_ID', 'Customer_Name']].head(20))

# Total orders and Total customers
print("Total Orders", df['Order_ID'].nunique())
print("Total Customers",df['Customer_ID'].nunique())

# TOP 10 Customers by Sales
Top_Customers=df.groupby("Customer_Name")['Sales'].sum().sort_values(ascending=False).head(10)
print(Top_Customers)

# Sales by Category 
category_sales=df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print(category_sales)

# sales by region
region_sales=df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print(region_sales)

# Pivot Table : category vs region sale
pivot =pd.pivot_table(df,values='Sales',
                      index='Category',
                      columns='Region',
                      aggfunc='sum')
print(pivot)


# Profit by category and region
pivot1=pd.pivot_table(df,
                      values='Profit',
                      index='Region',
                      columns='Category',
                      aggfunc='sum')
print(pivot1)


# Sales by Region and payment method
pivot3=pd.pivot_table(df,
                      values='Sales',
                      index='Region',
                      columns='Payment_Mode',
                      aggfunc='sum')
print(pivot3)


# CHART: Sales by Category
plt.figure(figsize=(8,5))
plt.bar(category_sales.index, category_sales.values, color='skyblue')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.show()



# CHART: Sales by Region
region_sales=df.groupby('Region')['Sales'].sum()
plt.figure(figsize=(7,5))
plt.bar(region_sales.index,region_sales.values, color='orange')
plt.title('Sales by region')
plt.xlabel('Region')
plt.ylabel('Sales')
plt.show()


# Seaborn Chart 1: Sales by Category
plt.figure(figsize=(8,5))
sns.barplot(x=category_sales.index, y=category_sales.values, palette='viridis')
plt.title('Sales by Category - Seaborn')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.show()


# Seaborn Chart 2: Sales by Region
plt.figure(figsize=(8,5))
sns.barplot(x=region_sales.index, y=region_sales.values, palette='magma')
plt.title('Sales by Region - Seaborn')
plt.xlabel('Region')
plt.ylabel('Sales')
plt.show()


#====================================================================
# CONCLUSION:
# In this project, I analysed Ecommerce Sales data using Python,
# Pandas, NumPy, and Matplotlib.
# I performed data cleaning, data analysis, and visualization.
# Electronics had the highest sales, and the East region
# generated the highest sales.
# This project helped me understand how Python can be used
# to analyse business data and support better decisions.
#=====================================================================