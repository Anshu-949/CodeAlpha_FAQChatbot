import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.title("FAQ Chatbot")

faq = pd.read_csv("faq.csv")

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(faq["Question"])

question = st.text_input("Ask your question")

if st.button("Ask"):
    
    user_vector = vectorizer.transform([question])
    
    similarity = cosine_similarity(user_vector, vectors)
    
    index = similarity.argmax()
    
    st.success(faq.iloc[index]["Answer"])
