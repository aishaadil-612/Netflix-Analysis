import pandas as pd
import matplotlib.pyplot as plt
#usimg pandas to clean data
df =pd.read_csv("netflix_titles_nov_2019.csv" , encoding = "latin1",engine ='python',on_bad_lines='skip')
print(df.head())
print(df.info())
print("descriptive statistics ",df.describe())
df.fillna("",inplace = True)
print("Counts of missing values",df.isnull().sum())
#barchart 1st chart

type_count = df['type'].value_counts()
plt.figure(figsize=(8,6))
plt.bar(type_count.index,type_count.values,color =['skyblue','orange'])
plt.title("Movies vs Shows")
plt.xlabel("types")
plt.ylabel("counts")
# plt.legend()
plt.tight_layout()
plt.savefig('MoviesVSshows1.png',dpi = 200)
# plt.show()
#piechart
#2nd chart
type_ratings = df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(type_ratings,labels=type_ratings.index,autopct='%1.1f%%')
plt.title("percentage of content Rating")
plt.tight_layout()
plt.savefig('percentageofrating2.png')
# plt.show()
#duration of movie
#histogram
#3rd chart
movie = df[df['type']=='Movie'].copy()
movie['duration_int']=movie['duration'].str.replace('min','').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie['duration_int'],bins=30,color ='green',edgecolor='black')

plt.title("Durations chart")
plt.xlabel("types")
plt.ylabel("counts")
plt.tight_layout()
plt.savefig('durationordistribution3.png')
# plt.show()
#line plot
#4th chart
count = df['release_year'].value_counts()
plt.figure(figsize=(8,6))
plt.plot(count.index,count.values,color ='purple',marker='s',label='release year')
plt.title("Release Year lineplot")
plt.xlabel("years")
plt.ylabel("Releases")
# plt.legend()
plt.tight_layout()

plt.savefig('releaseofmovie4.png')
plt.show()
#scatterone
#5th chart
counts = df['release_year'].value_counts()
plt.figure(figsize=(8,6))
plt.scatter(counts.index,counts.values,color ='blue',marker='d',label='release year')
plt.title("Release year vs shows")
plt.xlabel("years")
plt.ylabel("Releases")
# plt.legend()
plt.tight_layout()

plt.savefig('releases4.png')
plt.show()
#horizontalbarwork
# 6th chart
cou = df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(cou.index,cou.values,color =['skyblue','orange'])
plt.title("countries")
plt.xlabel("types")
plt.ylabel("counts")
# plt.legend()
plt.tight_layout()
plt.savefig('country5.png',dpi = 200)
#subplots
# 7th chart
content = df.groupby(['release_year','type']).size().unstack().fillna(0)
fig, ax = plt.subplots(1,2,figsize=(12,5))
ax[0].plot(content.index,content['Movie'],color ='pink')
ax[0].set_title('movies released per year')
ax[0].set_ylabel;('movies')
ax[0].set_xlabel('year')
#2nd plot tv shows
ax[0].plot(content.index,content['TV Show'],color ='red')
ax[0].set_title('TVSHOWS released per year')
ax[0].set_ylabel;('Tv shows')
ax[0].set_xlabel('year')

fig.suptitle("Comparision of TV Shows ,Movies per year")
# plt.tight_layout()
plt.savefig('releaseperyear.png',dpi = 200)