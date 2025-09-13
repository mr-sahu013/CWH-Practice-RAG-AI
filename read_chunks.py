import requests
import os
import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
        })


    embedding = r.json()["embeddings"]
    return embedding

jsons = os.listdir("jsons")  # List all the jsons
# print(jsons)
my_dict = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        content = json.load(f)
    print(f"Creating embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])

    for i, chunk in enumerate(content['chunks']):
        # print(chunk)
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dict.append(chunk)
        # if(i==5):  #Read 5 chunks for now
        #     break

# print(my_dict)

df = pd.DataFrame.from_records(my_dict)
print(df)
incoming_queary = input("Ask a Question: ")
question_embedding = create_embedding([incoming_queary])[0]
# print(question_embedding)


# Find similarity of question embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding'].shape))
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
print(similarities)
top_results = 3
max_index = similarities.argsort()[::-1][0:top_results] 
print(max_index)
new_df = df.loc[max_index]
print(new_df[["title", "number", "text"]])



