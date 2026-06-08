import chromadb


client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    "aws_docs"
)


def get_all_chunks():

    results = collection.get()

    return results["documents"]