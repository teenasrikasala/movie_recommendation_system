# Movie Recommendation System

A content-based movie recommendation system that suggests movies with similar plots, genres, keywords, cast, and crew. The project includes a Jupyter notebook for data processing and model creation, plus a Streamlit web interface for selecting a movie and viewing recommendations.

## Features

- Select a movie from an interactive dropdown.
- Generate five movie recommendations for the selected title.
- Uses text features from overview, genres, keywords, cast, and crew.
- Applies text stemming and TF-IDF vectorization.
- Ranks movies using cosine similarity.
- Provides a simple Streamlit user interface.

## Dataset

This project uses the TMDB 5000 Movie Dataset:

- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

The two files are joined by movie title and used to build the recommendation features.

## How It Works

1. Load the movie and credits datasets.
2. Merge the datasets and remove rows with missing data.
3. Combine the movie overview, genres, keywords, cast, and crew into a text tag.
4. Convert tags to lowercase and normalize the text.
5. Apply stemming to reduce words to their base form.
6. Transform the tags with `TfidfVectorizer`.
7. Calculate cosine similarity between all movie vectors.
8. Return the five closest movies, excluding the selected movie itself.

## Project Structure

```text
assignment-20/
|-- RECOMMENDATION_SYSTEM.ipynb
|-- tmdb_5000_movies.csv
|-- tmdb_5000_credits.csv
|-- c.pickle
|-- similarity.joblib
|-- requirements.txt
|-- README.md
`-- UI_FOR_RS_TASK6/
    |-- app.py
    |-- c.pickle
    |-- similarity.joblib
    `-- requirements.txt
```

## Installation

Python 3.9 or later is recommended.

1. Clone or download this project.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Install the required packages:

```powershell
pip install -r requirements.txt
```

## Run the Web Application

From the project root, start the Streamlit app:

```powershell
cd UI_FOR_RS_TASK6
streamlit run app.py
```

Open the local URL shown by Streamlit in your browser. Choose a movie and click **Recommend** to see five similar movies.

## Build or Retrain the Model

Open and run `RECOMMENDATION_SYSTEM.ipynb` in Jupyter Notebook or JupyterLab:

```powershell
jupyter notebook RECOMMENDATION_SYSTEM.ipynb
```

Running the notebook prepares the movie data and writes the generated model files:

- `c.pickle` contains the processed movie dataframe.
- `similarity.joblib` contains the cosine similarity matrix.

If the notebook is run from the project root, copy both generated files into `UI_FOR_RS_TASK6/` before launching the app.

## Technologies Used

- Python
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Streamlit
- Joblib
- Pickle

## Limitations

- Recommendations are based on movie metadata rather than user behavior.
- The system cannot personalize results for individual users.
- Movies missing required metadata may affect recommendation quality.
- Results depend on the fixed TMDB 5000 dataset and are not updated automatically.
