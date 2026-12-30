#making a bar chart of disney movies!
import matplotlib.pyplot as plt
import pandas as pd
#creating data as a dictionary
data = {
    "Movie Title": ["Snow White (1937)", "Bambi (1942)", "Cinderella (1950)", "Alice in Wonderland (1951)", "The Lady and the Tramp (1955)", "One Hundred and one Dalmatians (1961)", "The Jungle Book (1967)", "Robin Hood (1973)", "The Little Mermaid (1989)", "Beauty and the Beast (1991)", "Aladdin (1992)", "The Lion King (1994)", "Pocahontas (1995)", "The Hunchback of Notre Dame (1996)", "Hercules (1997)", "Mulan (1998)", "Tarzan (1999)", "The Emperor's New Groove (2000)", "Lilo & Stitch (2002)", "Finding Nemo (2003)", "Ratatouille (2007)", "WALLE (2008)", "Up (2009)", "Tangled (2010)","Brave (2012)", "Frozen (2013)", "Zootopia (2016)", "Moana (2016)", "Onward (2020)", "Raya and the Last Dragon (2021)", "Luca (2021)", "Encanto (2021)","Turning Red (2022)","Elemental (2023)","Wish (2023)","Hoppers (2026)"],
    "Rating": [7.6, 7.3, 7.3, 7.3, 7.3, 7.3, 7.6, 7.5, 7.6, 8.0, 8.0, 8.5, 6.7, 7.0, 7.3,7.7,7.3, 7.4, 7.4,8.2, 8.1,8.4,8.3,7.7,7.1, 7.4, 8.0,7.6,7.4,7.3,7.4,7.2,6.9,7.0,5.5,7.2],
}
df=pd.DataFrame(data) #will take the dictionary keys as columns and values as rows

#main
choice = input("Do you want to see: the full chart of data (F), a specific rating (S), or the original dataframe (O)?")
if choice.lower() == "f":
    df_plot=df.plot(kind = "bar", title = "IMDB ratings of 35 Disney movies from 1937 to 2026 ",x="Movie Title",y="Rating",color='crimson',figsize=(10,12)) #kind makes it a bar chart, figsize stretches out the image
    plt.yticks([5.2,5.4,5.6,5.8,6.0,6.2,6.4,6.8,7.0,7.2,7.4,7.6,7.8,8.0,8.2]) #custom y increments
    plt.ylim(5.2,8.2)
    plt.tight_layout()
    plt.show() #displays the bar chart!

elif choice.lower() == "s":
    choice_rating = input("movies with a rating of less than 7.5 (less) or greater than 7.5? (greater)")
    if choice_rating.lower() == "less":
        filtered_df = df[df["Rating"]<7.5]
        df_plot = filtered_df.plot(kind="bar", title="IMDB ratings of 35 Disney movies from 1937 to 2026 with a rating of <7.5 ", x="Movie Title", y="Rating", color='blue', figsize=(10, 12))
        plt.tight_layout()
        plt.show()

    elif choice_rating.lower() == "greater":
        filtered_df = df[df["Rating"] > 7.5]
        filtered_df.plot(kind="bar", title="IMDB ratings of 35 Disney movies from 1937 to 2026 with a rating of >7.5 ", x="Movie Title", y="Rating", color='green', figsize=(10, 12))
        plt.tight_layout()
        plt.show()
elif choice.lower() == "o":
    print(df)

#Data Courtesy of https://www.imdb.com/list/ls527908511
