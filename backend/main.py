from fastapi import FastAPI
from elasticsearch import Elasticsearch

app = FastAPI()

es = Elasticsearch(
    hosts=["https://localhost:9200"],
    basic_auth=("elastic", "BDW3b7=HFur9oq==Y+hO"),
    verify_certs=False
)

@app.get("/search")
def search(q: str):
    query = {
        "query": {
            "multi_match": {
                "query": q,
                "fields": ["Title", "Abstract", "Claims", "Description", "Assignee"]
            }
        }
    }
    res = es.search(index="patents", body=query)
    return res["hits"]["hits"]
