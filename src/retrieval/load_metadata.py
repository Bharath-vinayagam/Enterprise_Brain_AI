import chromadb


def get_all_metadata():

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_collection(
        name="aws_docs"
    )

    results = collection.get(
        include=["metadatas"]
    )

    return results["metadatas"]