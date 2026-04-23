# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('dark_background')
sns.set_palette("coolwarm")

# 2. Load Dataset
data = pd.read_csv(r"C:\Users\hp\Downloads\New folder\New folder\Crime_Data_from_2020_to_Present.csv")
print("Dataset Loaded Successfully!\n")

# 3. Data Info
print(data.head())
print(data.info())
print(data.isnull().sum())

# 4. Data Cleaning
data['DATE OCC'] = pd.to_datetime(data['DATE OCC'], errors='coerce')
data = data.dropna()

# -----------------------------------------
# 5. BAR CHART - Top Crime Types
print("\n📊 BAR CHART: Top 10 Crime Types")

plt.figure(figsize=(12,6), facecolor='#1e1e2f')
data['Crm Cd Desc'].value_counts().head(10).plot(kind='bar', color='cyan')

plt.title("Bar Chart: Top 10 Crime Types\n(Shows most frequent crimes)", color='white')
plt.xlabel("Crime Type")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
# 6. LINE GRAPH - Crime Trend
print("\n📈 LINE GRAPH: Crime Trend Over Years")

plt.figure(figsize=(10,5), facecolor='#1e1e2f')
data['DATE OCC'].dt.year.value_counts().sort_index().plot(
    kind='line', marker='o', color='yellow'
)

plt.title("Line Graph: Crime Trend Over Years\n(Shows crime changes over time)", color='white')
plt.xlabel("Year")
plt.ylabel("Number of Crimes")
plt.grid(True)
plt.show()

# -----------------------------------------
# 7. BAR CHART - Crime Areas
print("\n📊 BAR CHART: Top Crime Areas")

plt.figure(figsize=(12,6), facecolor='#1e1e2f')
data['AREA NAME'].value_counts().head(10).plot(kind='bar', color='orange')

plt.title("Bar Chart: Top Crime Areas\n(Shows high crime locations)", color='white')
plt.xlabel("Area")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
# 8. PIE CHART - Gender Distribution
print("\n🥧 PIE CHART: Victim Gender Distribution")

plt.figure(figsize=(6,6), facecolor='#1e1e2f')
data['Vict Sex'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Pie Chart: Victim Gender Distribution\n(Shows gender percentage)", color='white')
plt.ylabel("")
plt.show()

# -----------------------------------------
# 9. HISTOGRAM - Age Distribution
print("\n📊 HISTOGRAM: Victim Age Distribution")

plt.figure(figsize=(8,5), facecolor='#1e1e2f')
data['Vict Age'].plot(kind='hist', bins=20, color='lime', edgecolor='black')

plt.title("Histogram: Victim Age Distribution\n(Shows age frequency)", color='white')
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
# 10. BAR CHART - Weapons
print("\n📊 BAR CHART: Top Weapons Used")

plt.figure(figsize=(12,6), facecolor='#1e1e2f')
data['Weapon Desc'].value_counts().head(10).plot(kind='bar', color='magenta')

plt.title("Bar Chart: Top Weapons Used\n(Shows commonly used weapons)", color='white')
plt.xlabel("Weapon")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
# 11. LINE GRAPH - Crime by Hour
print("\n📈 LINE GRAPH: Crime Distribution by Hour")

data['TIME OCC'] = data['TIME OCC'].astype(str).str.zfill(4)
data['Hour'] = data['TIME OCC'].str[:2]

plt.figure(figsize=(10,5), facecolor='#1e1e2f')
data['Hour'].value_counts().sort_index().plot(
    kind='line', marker='o', color='cyan'
)

plt.title("Line Graph: Crime by Hour\n(Shows peak crime hours)", color='white')
plt.xlabel("Hour")
plt.ylabel("Number of Crimes")
plt.grid(True)
plt.show()

# -----------------------------------------
# 12. HEATMAP - Correlation
print("\n🔥 HEATMAP: Correlation Analysis")

plt.figure(figsize=(10,6), facecolor='#1e1e2f')
numeric_data = data.select_dtypes(include=np.number)
sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")

plt.title("Heatmap: Feature Correlation\n(Shows relationships between variables)", color='white')
plt.show()

# -----------------------------------------
# 13. BAR CHART - Area vs Crime Count
print("\n📊 BAR CHART: Area vs Crime Count")

area_crime = data.groupby("AREA NAME")["Crm Cd"].count().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6), facecolor='#1e1e2f')
area_crime.plot(kind='bar', color='red')

plt.title("Bar Chart: Area vs Crime Count\n(Compares crime across areas)", color='white')
plt.xlabel("Area")
plt.ylabel("Crime Count")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
# 14. SCATTER PLOT - Age vs Crime
print("\n🔵 SCATTER PLOT: Victim Age vs Crime Code")

plt.figure(figsize=(8,5), facecolor='#1e1e2f')
sns.scatterplot(
    x=data['Vict Age'],
    y=data['Crm Cd'],
    color='yellow',
    alpha=0.6
)

plt.title("Scatter Plot: Age vs Crime Code\n(Relationship between age & crime)", color='white')
plt.xlabel("Victim Age")
plt.ylabel("Crime Code")
plt.grid(alpha=0.3)
plt.show()

# -----------------------------------------
print("\n✅ ALL CHART TYPES DISPLAYED SUCCESSFULLY!")
