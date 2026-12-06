import streamlit as st
import pickle
import joblib
st.title("Movie Recommendation System")
@st.cache_resource
def movie_load():
 with open('c.pickle','rb') as m:
    return pickle.load(m)
@st.cache_resource 
def similarity_load():
   with open('UI_FOR_RS_TASK6/similarity.joblib','rb') as s:
       return joblib.load(s)
movies=movie_load()
similarity=similarity_load()   
if similarity.shape!=(len(movies),len(movies)):
    st.write("The similarity matrix and the movies dataset do not match in size. Please check the data.")
    st.stop()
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