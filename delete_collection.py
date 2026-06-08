import chromadb

client = chromadb.PersistentClient(path="chroma_db")

try:
    client.delete_collection("aws_docs")
    print("Collection deleted successfully")
except Exception as e:
    print("Collection does not exist:", e)