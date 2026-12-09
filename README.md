# 🎬 CineMatch — Movie Recommendation System

CineMatch is a beginner-friendly movie recommendation website built with Python, Streamlit, Pandas and Scikit-learn. Choose a movie and get recommendations based on similar genres, story descriptions and keywords.

## Features
- Content-based movie recommendations
- TF-IDF feature extraction and cosine similarity
- Search the starter collection by title, genre or story
- Movie rating, year, genre and story details
- Responsive Streamlit interface
- Easy-to-edit CSV dataset

## Project structure
```text
Movie-Recommendation-System/
├── app.py
├── recommender.py
├── movies.csv
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
│   └── style.css
└── screenshots/
    └── README.md
```

## Requirements
- Python 3.9 or newer
- pip

## Run locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the website:
   ```bash
   streamlit run app.py
   ```
6. Streamlit will show a local address, usually `http://localhost:8501`. Open it in your browser.

## How it works
1. The app reads movie information from `movies.csv`.
2. It combines each movie's genres, overview and keywords.
3. `TfidfVectorizer` converts text into numerical feature vectors.
4. Cosine similarity measures how close the movie feature vectors are.
5. The app returns the most similar movies, excluding the selected movie.

## Dataset
The included `movies.csv` is a small starter/demo dataset created for this project. It is not a complete commercial movie catalogue. You can expand it by adding rows with the same columns:

`movie_id, title, genres, overview, keywords, rating, year, poster_url`

For `genres`, separate multiple genres with `|`. `poster_url` is optional; leave it blank if you do not have a poster image URL.

## Important project note
This is a **content-based recommendation system**, not a production-scale recommender. Similarity is based on movie text metadata, not personal viewing history or live user ratings.

## Future improvements
- Add a larger, properly licensed movie dataset
- Add movie posters and trailer links
- Add user accounts and watchlists
- Add filters for genre, year and rating
- Deploy the app publicly with Streamlit Community Cloud

## Resume description
**Movie Recommendation System | Python, Pandas, Scikit-learn, Streamlit**  
Developed an interactive movie recommendation website using content-based filtering. Applied TF-IDF vectorization and cosine similarity to recommend movies based on genres, descriptions and keywords. Built a searchable interface using Streamlit.

## Author
Add your name and GitHub profile here before publishing.
