import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("D:/Projects/fifa_players_projects/data/fifa_players_1000.csv") # bang gia tri tu tao KHONG chinh xacv
# print(df.head())
# print(df.info())
# print(df.isnull().sum())
print(df.describe()) # bang gia tri xac suat

#top 10 cau thu co OVR cao nhat 
top10 = df.sort_values(
    by="Overall",
    ascending=False
)
print(top10[["Name","Overall"]].head(10))
top10.to_csv("D:/Projects/fifa_players_projects/data/top10.csv", index=False)

#cau thu viet nam
vn = df[df["Nationality"]=="Vietnam"]
print(vn)

#bang quoc gia co cau thu gia tri 
country = df["Nationality"].value_counts().head(10)
plt.bar(country.index, country.values)
plt.xticks(rotation=45)
plt.show()
