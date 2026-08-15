import streamlit as st
import pickle
import pandas as pd

df=pickle.load(open("songs_df.pkl","rb"))
similarity=pickle.load(open("similarity.pkl","rb"))


st.title('Music Recommender App')

df1=pd.read_csv("Bollywood_Songs_With_Album_Genre.csv")

song_list=df["song_name"].dropna().unique().tolist()

selected_song=st.selectbox("Select a song",song_list)


# user_input=st.text_input('Enter a song name')

def recommend(song):
    song=song.lower()
    
    index=df[df['song_name'].str.lower()==song.lower()].index[0]

    distance=similarity[index]
    songs_list=sorted(list(enumerate(distance)),
                    reverse=True,key=lambda x:x[1])[1:6]
    rec=[]
    for i,score in songs_list:
        rec.append({
            "song":df.iloc[i]["song_name"],
            "artist":df.iloc[i]["artist"],
            "genre":df.iloc[i]["genre"],
            "album":df.iloc[i]["album"],
            "thumbnail":df.iloc[i]["thumbnail"] if
            "thumbnail" in df.columns else None
        })
    return rec
        # recommendation.append(f"{song_name} - {artist_name} - {genre} - {album}")
#         recommendation.append(
#                     df.iloc[i[0]]['song_name']
#                     df.iloc[i[0]]['artist']
                    
#         )
        
    
if st.button("Recommend"):
    try:
        idx=df[df['song_name'].str.lower()==selected_song.lower()].index[0]
        st.subheader("You searched for:")
        col1,col2=st.columns([1,3])
        with col1:
                if "thumbnail" in df.columns:
                    st.image(df.iloc[idx]["thumbnail"], width=100)
                else:
                    st.write("No thumbnail available")
        with col2:
                st.write("**Song:**",df.iloc[idx]["song_name"])
                st.write("**Artist:**",df.iloc[idx]["artist"])
                
    except:
        st.write("Song not found.")
        st.stop()
    
    st.subheader("Recommended Song")
    result=recommend(selected_song)

    for item in result:
        col1,col2=st.columns([1,3])
        with col1:
            if item["thumbnail"]:
                st.image(item["thumbnail"], width=100)
            else:
                st.write("No thumbnail available")
        with col2:
            st.write("**Song:**",item["song"])
            st.write("**Artist:**",item["artist"])
            st.write("**Genre:**",item["genre"])
            st.write("**Album:**",item["album"])