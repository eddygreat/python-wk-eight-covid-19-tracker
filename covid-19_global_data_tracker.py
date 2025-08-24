# 📦 Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# 📥 Load Data and assign it to df
df = pd.read_csv('owid-covid-data.csv')

#Check columns: df.columns.
check_columns = df.columns
print(check_columns)
#Preview the first few
rows= df.head()
print(rows)

# Check for missing values in the dataset
missing_values = df.isnull().sum()
print(missing_values)

#convert the date column into proper datetime objects using pandas'  function.
df['date'] = pd.to_datetime(df['date'])

# 🌍 Filter Countries of Interest
countries = ['Nigeria', 'USA', 'India', 'UK', 'Ghana']
df = df[df['location'].isin(countries)]

# 🧹 Data Cleaning
df = df.dropna(subset=['date', 'total_cases', 'total_deaths'])
df.ffill( inplace=True)

# 📊 EDA: Cases & Deaths Over Time
plt.figure(figsize=(12,6))
for country in countries:
    country_df = df[df['location'] == country]
    plt.plot(country_df['date'], country_df['total_cases'], label=country)
plt.title('Total COVID-19 Cases Over Time')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.show()

# 💀 Death Rate Calculation
df['death_rate'] = df['total_deaths'] / df['total_cases']

# 💉 Vaccination Progress
plt.figure(figsize=(12,6))
for country in countries:
    country_df = df[df['location'] == country]
    plt.plot(country_df['date'], country_df['total_vaccinations'], label=country)
plt.title('Total Vaccinations Over Time')
plt.xlabel('Date')
plt.ylabel('Vaccinations')
plt.legend()
plt.show()

# 🗺️ Choropleth Map (Latest Date)
latest_date = df['date'].max()
latest_df = df[df['date'] == latest_date]
fig = px.choropleth(latest_df,
                    locations='iso_code',
                    color='total_cases',
                    hover_name='location',
                    title='Global COVID-19 Cases')
fig.show()

# 📝 Insights (Markdown Example)
"""
### Key Insights
- 🇺🇸 USA had the highest total cases by [latest_date].
- 🇳🇬 Nigeria showed a slower vaccination rollout compared to India and USA.
- 📉 Death rate trends varied significantly across countries.
"""