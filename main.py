from fastapi import FastAPI
from models import QueryInput, StoreInput
from retrieval import retrieve_similar
from store import load_data, save_data

app = FastAPI(
    title="VARYNT ML Retrieval System"
)

@app.get("/")
def home():
    return {
        "message": "ML Retrieval System Running"
    }

@app.post("/retrieve")
def retrieve(query: QueryInput):

    result = retrieve_similar(query.query)

    return result

@app.post("/store")
def store_input(input_data: StoreInput):

    data = load_data()

    new_item = {
        "id": len(data) + 1,
        "text": input_data.text
    }

    data.append(new_item)

    save_data(data)

    return {
        "message": "Input stored successfully",
        "data": new_item
    }