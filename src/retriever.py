print("Loaded retriever.py")

def get_retriever(db):
    print("get_retriever loaded")
    return db.as_retriever(
        search_kwargs={"k": 3}
    )