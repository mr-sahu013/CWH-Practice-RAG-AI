
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import requests
import joblib

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
        })


    embedding = r.json()["embeddings"]
    return embedding

df = joblib.load("embeddings.joblib")


incoming_queary = input("Ask a Question: ")
question_embedding = create_embedding([incoming_queary])[0]
# print(question_embedding)


# Find similarity of question embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding'].shape))
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
# print(similarities)
top_results = 3
max_index = similarities.argsort()[::-1][0:top_results] 
# print(max_index)
new_df = df.loc[max_index]
# print(new_df[["title", "number", "text"]])


for index, item in new_df.iterrows():
    print(index, item["title"], item["number"], item["text"], item["start"], item["end"])