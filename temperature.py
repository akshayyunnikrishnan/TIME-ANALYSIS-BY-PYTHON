import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("GlobalLandTemperaturesByCity.csv")
print(df.head())
print(df.dtypes)
print(df.shape)
print(df.isnull().sum())
df.dropna(inplace=True)
print(df.shape)
df.rename(columns={'dt':'Date','AverageTemperature':'Avg_Temp','AverageTemperatureUncertainty':'Confidence_Interval_Temp'},inplace=True)
print(df.head())
df['Date']=pd.to_datetime(df['Date'],format="mixed")
print(df.head())
print(df.dtypes)
df['Year']=df['Date'].dt.year
print(df.head())
avg_temp_country = df.groupby(['Country','Year'])['Avg_Temp'].mean().reset_index()
print(avg_temp_country.head())

plt.figure(figsize=(12,6))
sns.lineplot(x="Year",y="Avg_Temp",hue="Country",data=avg_temp_country)
plt.title("AVERAGE TEMPARATURE OVERTIME BY COUNTRY")
plt.xlabel("Year")
plt.ylabel("Avg_Temp")
plt.show()














