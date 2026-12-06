import streamlit as st
import pickle
import pandas as pd
import sklearn
import nltk
import joblib
st.title("Movie Recommendation System")
with open('c.pickle','rb') as m:
    movies=pickle.load(m)
similarity=joblib.load('UI_FOR_RS_TASK6/similarity.joblib')    
movies_names=movies['title'].values
def recommend(name_of_movies):
    mi=movies[movies['title']==name_of_movies].index[0]
    re=similarity[mi]
    m_l=sorted(enumerate(re),reverse=True,key=lambda x:x[1])[1:6]
    r_m=[]    
    for i in m_l:
        r_m.append(movies.iloc[i[0]].title)
    return r_m

name_of_movies=st.selectbox('enter or select a movie from the dropdown',movies_names)    
if st.button("Recommend"):
    recommended_movies=recommend(name_of_movies)
    st.write("Recommended Movies are:")
    for i in recommended_movies:
        st.write(i)