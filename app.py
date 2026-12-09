import streamlit as st
import pandas as pd
from recommender import MovieRecommender

st.set_page_config(page_title="CineMatch | Movie Recommender", page_icon="🎬", layout="wide")

@st.cache_resource
def load_recommender():
    return MovieRecommender("movies.csv")

recommender = load_recommender()
movies = recommender.movies

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Outfit:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: radial-gradient(circle at 85% 0%, #252044 0, #11111b 38%, #0b0b12 100%); color: #f7f5ff; }
.block-container { padding-top: 2rem; max-width: 1200px; }
.hero { padding: 35px 34px; border: 1px solid #343044; border-radius: 22px; background: linear-gradient(120deg,rgba(108,70,190,.28),rgba(30,30,48,.72)); margin-bottom: 24px; }
.hero h1 { font-family: Outfit,sans-serif; font-size: 48px; margin: 0; color: #fff; }
.hero p { color: #c9c3d8; font-size: 17px; margin: 8px 0 0; }
.tag { color:#c7a7ff; font-weight:700; letter-spacing:2px; font-size:12px; }
.poster { height:105px; border-radius:12px; background:linear-gradient(135deg,#563c85,#25213b); display:flex; align-items:center; justify-content:center; font-size:43px; margin-bottom:13px; }
.movie-title { color:#fff; font-family:Outfit,sans-serif; font-size:18px; font-weight:700; }
.movie-meta { color:#b9b3c9; font-size:12px; margin:5px 0 9px; }
.small-note { color:#aaa4b8; font-size:12px; }
div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label { color:#e8e2f4; }
.stButton button { background:#a77aff; color:#151020; border:0; border-radius:10px; font-weight:700; }
.stButton button:hover { background:#c19cff; color:#151020; border:0; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="tag">YOUR NEXT MOVIE NIGHT STARTS HERE</div>
  <h1>🎬 CineMatch</h1>
  <p>Discover movies you'll love. Pick a movie and we'll find titles with similar genres and story themes.</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([3, 1])
with left:
    selected = st.selectbox("Choose a movie you like", sorted(movies["title"].tolist()), index=0)
with right:
    count = st.selectbox("Recommendations", [5, 8, 10], index=0)

if st.button("✨ Find my movies", use_container_width=True):
    results = recommender.recommend(selected, n=count)
    st.session_state["selected_movie"] = selected
    st.session_state["results"] = results

if "results" in st.session_state:
    st.markdown(f"## Because you liked **{st.session_state['selected_movie']}**")
    results = st.session_state["results"]

    # FIX: A Pandas DataFrame cannot be checked with `if not results`.
    if results.empty:
        st.info("No recommendations found. Try another movie.")
    else:
        cols = st.columns(5)
        for i, (_, movie) in enumerate(results.iterrows()):
            with cols[i % 5]:
                poster_url = str(movie.get("poster_url", "")).strip()
                if poster_url and poster_url.lower() != "nan":
                    st.image(poster_url, use_container_width=True)
                else:
                    st.markdown('<div class="poster">🍿</div>', unsafe_allow_html=True)

                st.markdown(f'<div class="movie-title">{movie["title"]}</div>', unsafe_allow_html=True)
                st.markdown(
                    f'<div class="movie-meta">⭐ {movie["rating"]}/10 &nbsp; • &nbsp; {int(movie["year"])}</div>',
                    unsafe_allow_html=True
                )
                st.markdown(
                    f'<div class="small-note">{str(movie["genres"]).replace("|", " · ")}</div>',
                    unsafe_allow_html=True
                )
                with st.expander("Story"):
                    st.write(movie["overview"])

st.markdown("---")
st.markdown("### Explore the collection")
query = st.text_input("Search by movie title or genre", placeholder="Try 'space', 'romance' or 'Batman'")

if query:
    matched = movies[
        movies["title"].str.contains(query, case=False, na=False) |
        movies["genres"].str.contains(query, case=False, na=False) |
        movies["overview"].str.contains(query, case=False, na=False)
    ]
    st.caption(f"{len(matched)} result(s)")
    st.dataframe(
        matched[["title", "year", "genres", "rating"]],
        use_container_width=True,
        hide_index=True
    )
else:
    st.caption(f"Browse our starter collection of {len(movies)} movies. Search by title, genre or story.")

st.markdown("---")
st.markdown(
    '<p class="small-note" style="text-align:center">CineMatch • Built with Python, Pandas, Scikit-learn & Streamlit</p>',
    unsafe_allow_html=True
)
