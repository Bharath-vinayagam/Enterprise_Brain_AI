import chromadb
from sentence_transformers import SentenceTransformer

# ----------------------------------------
# Load Embedding Model
# ----------------------------------------

print("Loading Model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

print("Model Loaded Successfully")

# ----------------------------------------
# Connect ChromaDB
# ----------------------------------------

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    name="aws_docs"
)

# ----------------------------------------
# User Query
# ----------------------------------------

query = "Amazon EC2"

# ----------------------------------------
# Convert Query → Embedding
# ----------------------------------------

query_embedding = model.encode(
    query
).tolist()

# ----------------------------------------
# Vector Search
# ----------------------------------------

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=20,
    include=[
        "documents",
        "distances",
        "metadatas"
    ]
)

# ----------------------------------------
# Filter Good Chunks
# ----------------------------------------

good_chunks = []

for doc, distance in zip(
    results["documents"][0],
    results["distances"][0]
):

    # Keep only relevant chunks
    if distance < 1.0:

        good_chunks.append(
            {
                "document": doc,
                "distance": distance
            }
        )

# ----------------------------------------
# Display Results
# ----------------------------------------

if len(good_chunks) == 0:

    print("\nNo relevant information found.")

else:

    print("\n")

    for idx, chunk in enumerate(
        good_chunks,
        start=1
    ):

        print("=" * 80)

        print(
            f"RESULT {idx}"
        )

        print(
            f"Distance: {round(chunk['distance'], 4)}"
        )

        print(
            chunk["document"][:1000]
        )

        print("\n")