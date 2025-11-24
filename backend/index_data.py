import pandas as pd
from elasticsearch import Elasticsearch, helpers
from tqdm import tqdm
import warnings
warnings.filterwarnings("ignore")


# 1. CONNECT TO ELASTICSEARCH

es = Elasticsearch(
    hosts=["https://localhost:9200"],
    basic_auth=("elastic", "BDW3b7=HFur9oq==Y+hO"), 
    verify_certs=False
)

print("Connected:", es.info())


# 2. CREATE INDEX WITH MAPPINGS

index_name = "patents"

mapping = {
    "mappings": {
        "properties": {
            "Patent ID": {"type": "keyword"},
            "Title": {"type": "text"},
            "Assignee": {"type": "text"},
            "Priority Date": {"type": "date", "format": "yyyy-MM-dd"},
            "Publication Date": {"type": "date", "format": "yyyy-MM-dd"},
            "Abstract": {"type": "text"},
            "Claims": {"type": "text"},
            "Description": {"type": "text"}
        }
    }
}

# delete old index
if es.indices.exists(index=index_name):
    es.indices.delete(index=index_name)

es.indices.create(index=index_name, body=mapping)
print(f"Created index: {index_name}")



# 3. LOAD CSV

csv_path = r"../data/patent_data_cleaned_7500.csv"  

df = pd.read_csv(csv_path)

# convert date columns
for col in ["Priority Date", "Publication Date"]:
    df[col] = pd.to_datetime(df[col], errors="coerce").dt.strftime('%Y-%m-%d')


# -----------------------------
# 4. BULK UPLOAD
# -----------------------------
def generate_actions(df):
    for _, row in df.iterrows():
        yield {
            "_index": index_name,
            "_source": {
                "Patent ID": row["Patent ID"],
                "Title": row["Title"],
                "Assignee": row["Assignee"],
                "Priority Date": row["Priority Date"],
                "Publication Date": row["Publication Date"],
                "Abstract": row["Abstract"],
                "Claims": row["Claims"],
                "Description": row["Description"]
            }
        }

print("Uploading documents...")
helpers.bulk(es, generate_actions(df))
print("Upload complete! 🚀")
