
import streamlit as st
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

# Import animated music background
from music_background import music_background


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Bollywood Music Recommender",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. ACTIVATE ANIMATED BACKGROUND
# ==========================================

music_background()


# ==========================================
# 3. LOAD DATASET AND SIMILARITY MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_model():

    with open(BASE_DIR / "songs_df.pkl", "rb") as file:
        df = pickle.load(file)

    with open(BASE_DIR / "similarity.pkl", "rb") as file:
        similarity = pickle.load(file)

    return df.reset_index(drop=True), similarity


df, similarity = load_model()


# ==========================================
# 4. APPLICATION STYLING
# ==========================================

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: clamp(30px, 5vw, 48px);
    font-weight: 800;
    color: #6D28D9;
    margin-bottom: 5px;
    text-shadow: 0 4px 15px rgba(139,92,246,0.2);
}

.main-subtitle {
    text-align: center;
    font-size: 18px;
    color: #64748B;
    margin-bottom: 35px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.75);
    border-radius: 18px;
    backdrop-filter: blur(12px);
    transition: all 0.3s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 6px 25px rgba(139,92,246,0.18);
}

[data-testid="stImage"] img {
    border-radius: 15px;
    transition: transform 0.3s ease;
}

[data-testid="stImage"] img:hover {
    transform: scale(1.06);
}

.stButton > button {
    width: 100%;
    min-height: 50px;
    font-size: 18px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. APPLICATION HEADER
# ==========================================

st.markdown("""
<div class="main-title">
    🎵 Bollywood Music Recommender
</div>

<div class="main-subtitle">
    Discover your next favourite song.
    Feel the rhythm. Explore the melodies.
</div>
""", unsafe_allow_html=True)


# ==========================================
# 6. DATASET INFORMATION
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🎵 Total Songs", f"{len(df):,}")

with col2:
    st.metric("🎤 Total Artists", df["artist"].nunique())

with col3:
    st.metric("💿 Total Albums", df["album"].nunique())


# ==========================================
# 7. SONG SELECTION
# ==========================================

song_list = sorted(
    df["song_name"].dropna().unique().tolist()
)

selected_song = st.selectbox(
    "🎧 Search or select your favourite song",
    song_list,
    index=None,
    placeholder="Choose a Bollywood song..."
)


# ==========================================
# 8. RECOMMENDATION FUNCTION
# ==========================================

def recommend(song, number_of_songs=5):

    matches = df.index[
        df["song_name"].str.lower() == song.lower()
    ]

    if len(matches) == 0:
        return []

    index = matches[0]

    # Retrieve similarity scores
    distance = similarity[index]

    # Sort songs by similarity
    songs_list = sorted(
        enumerate(distance),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i, score in songs_list:

        # Exclude the originally selected song
        if i == index:
            continue

        recommendations.append({

            "song": df.iloc[i]["song_name"],

            "artist": df.iloc[i]["artist"],

            "genre": df.iloc[i]["genre"],

            "album": df.iloc[i]["album"],

            "thumbnail": df.iloc[i].get(
                "thumbnail", None
            ),

            "similarity": float(score)
        })

        if len(recommendations) == number_of_songs:
            break

    return recommendations


# ==========================================
# 9. THUMBNAIL DISPLAY FUNCTION
# ==========================================

def show_thumbnail(thumbnail, width=150):

    if pd.notna(thumbnail) and str(thumbnail).strip():

        try:
            st.image(thumbnail, width=width)

        except Exception:
            st.markdown("## 🎵")

    else:
        st.markdown("## 🎵")


# ==========================================
# 10. RECOMMENDATION BUTTON
# ==========================================

if st.button(
    "🎶 Discover Similar Songs",
    type="primary",
    disabled=selected_song is None
):

    st.session_state["searched_song"] = selected_song


# ==========================================
# 11. DISPLAY SELECTED SONG
# ==========================================

if "searched_song" in st.session_state:

    searched_song = st.session_state["searched_song"]

    matches = df.index[
        df["song_name"].str.lower()
        == searched_song.lower()
    ]

    if len(matches) == 0:

        st.error("Song not found.")
        st.stop()

    idx = matches[0]

    st.subheader("🎧 Your Selected Song")

    with st.container(border=True):

        col1, col2 = st.columns([1, 4])

        with col1:

            show_thumbnail(
                df.iloc[idx].get("thumbnail"),
                width=150
            )

        with col2:

            st.markdown(
                f"### {df.iloc[idx]['song_name']}"
            )

            st.write(
                "🎤 **Artist:**",
                df.iloc[idx]["artist"]
            )

            st.write(
                "💿 **Album:**",
                df.iloc[idx]["album"]
            )

            st.write(
                "🎼 **Genre:**",
                df.iloc[idx]["genre"]
            )


    # ======================================
    # 12. DISPLAY RECOMMENDATIONS
    # ======================================

    st.subheader("✨ Recommended Songs")

    st.caption(
        "Discover similar songs based on your selection."
    )

    results = recommend(searched_song)

    for rank, item in enumerate(results, start=1):

        with st.container(border=True):

            col1, col2, col3 = st.columns([1, 4, 1.5])

            with col1:

                show_thumbnail(
                    item["thumbnail"],
                    width=130
                )

            with col2:

                st.markdown(
                    f"### {rank}. {item['song']}"
                )

                st.write(
                    "🎤 **Artist:**",
                    item["artist"]
                )

                st.write(
                    "🎼 **Genre:**",
                    item["genre"]
                )

                st.write(
                    "💿 **Album:**",
                    item["album"]
                )

            with col3:

                similarity_score = np.clip(
                    item["similarity"], 0, 1
                )

                st.metric(
                    "Similarity",
                    f"{item['similarity'] * 100:.1f}%"
                )

                st.progress(float(similarity_score))


# ==========================================
# 13. APPLICATION FOOTER
# ==========================================

st.divider()

st.markdown("""
<p style="
    text-align: center;
    color: #64748B;
    font-size: 14px;
">
    🎵 Bollywood Music Recommendation System
    <br>
    Powered by Machine Learning | Built with Streamlit
    <br>
    Developed by Prikshit Sharma
</p>
""", unsafe_allow_html=True)
