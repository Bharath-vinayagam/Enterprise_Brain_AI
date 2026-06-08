import chromadb
from src.retrieval.reranker import rerank

from src.retrieval.service_detector import (
    detect_service
)

from src.retrieval.query_rewriter import (
    rewrite_question
)

from sentence_transformers import SentenceTransformer

from src.llm.llm_client import ask_llm

from src.memory.chat_memory import (
    add_message,
    get_chat_history
)

from src.retrieval.load_chunks import (
    get_all_chunks
)

from src.retrieval.load_metadata import (
    get_all_metadata
)

from src.retrieval.hybrid_search import (
    build_bm25,
    keyword_search
)

# --------------------------------------------------
# Embedding Model
# --------------------------------------------------

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

# --------------------------------------------------
# ChromaDB
# --------------------------------------------------

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    name="aws_docs"
)

# --------------------------------------------------
# BM25 Initialization
# --------------------------------------------------

all_chunks = get_all_chunks()

bm25 = build_bm25(all_chunks)

all_metadata = get_all_metadata()

print(all_metadata[:5])

# --------------------------------------------------
# Ask Question
# --------------------------------------------------

def ask_question(question):

    # ------------------------------------------
    # Chat History
    # ------------------------------------------

    history = get_chat_history()

    history_text = ""

    for msg in history[-6:]:

        history_text += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    # ------------------------------------------
    # Query Rewriting
    # ------------------------------------------

    effective_question = rewrite_question(
        question,
        history
    )

    print(
        f"\nEffective Question: {effective_question}"
    )

    # ------------------------------------------
    # Service Detection
    # ------------------------------------------


    service = detect_service(
        effective_question
    )

    print(
        f"\nDetected Service: {service}"
    )

    service_chunks = []

    if service:

        for chunk, metadata in zip(
            all_chunks,
            all_metadata
        ):

            if metadata.get("service") == service:

                service_chunks.append(chunk)
    
    print(
        f"Service Chunks: {len(service_chunks)}"
    )

    # ------------------------------------------
    # Embedding Search
    # ------------------------------------------

    query_embedding = model.encode(
        effective_question,
        normalize_embeddings=True
    )

    if service:

        results = collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=15,
            where={
                "service": service
            },
            include=[
                "documents",
                "distances",
                "metadatas"
            ]
        )

    else:

        results = collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=15,
            include=[
                "documents",
                "distances",
                "metadatas"
            ]
        )

    # ------------------------------------------
    # Vector Results
    # ------------------------------------------

    vector_chunks = []
    sources = []

    for doc, distance, metadata in zip(
        results["documents"][0],
        results["distances"][0],
        results["metadatas"][0]
    ):

        if distance < 0.7:

            vector_chunks.append(doc)

            sources.append(
                f"{metadata.get('source','Unknown')} | "
                f"Chunk {metadata.get('chunk_id','N/A')}"
            )

    print("=" * 50)
    print("SERVICE:", service)
    print("SERVICE CHUNKS:", len(service_chunks))
    print("=" * 50)

    # ------------------------------------------
    # BM25 Search
    # ------------------------------------------

    if service and len(service_chunks) > 0:

        service_bm25 = build_bm25(
            service_chunks
        )

        keyword_chunks = keyword_search(
            effective_question,
            service_chunks,
            service_bm25,
            top_k=5
        )

    else:

        keyword_chunks = keyword_search(
            effective_question,
            all_chunks,
            bm25,
            top_k=5
        )

    # ------------------------------------------
    # Merge Results
    # ------------------------------------------

    combined_chunks = list(
        dict.fromkeys(
            vector_chunks +
            keyword_chunks
        )
    )

    # ------------------------------------------
    # Rerank
    # ------------------------------------------

    reranked_chunks = rerank(
        effective_question,
        combined_chunks,
        top_k=5
    )

    # ------------------------------------------
    # Debug Retrieval
    # ------------------------------------------

    print("\nTOP VECTOR CHUNKS")

    for i, chunk in enumerate(
        vector_chunks[:3]
    ):

        print(f"\n[{i+1}]")
        print(chunk[:300])

    print("\nTOP BM25 CHUNKS")

    for i, chunk in enumerate(
        keyword_chunks[:3]
    ):

        print(f"\n[{i+1}]")
        print(chunk[:300])

    print("\nTOP RERANKED CHUNKS")

    for i, chunk in enumerate(
        reranked_chunks[:3]
    ):

        print(f"\n[{i+1}]")
        print(chunk[:300])

    # ------------------------------------------
    # No Context
    # ------------------------------------------

    if len(reranked_chunks) == 0:

        return (
            "I couldn't find relevant "
            "information in the documentation."
        )

    # ------------------------------------------
    # Build Context
    # ------------------------------------------

    compressed_chunks = []

    for chunk in reranked_chunks[:5]:

        compressed_chunks.append(
            chunk[:800]
        )

    context = "\n\n".join(
        compressed_chunks
    )


    # ------------------------------------------
    # Debug Context
    # ------------------------------------------

    print("\n")
    print("=" * 100)
    print("CONTEXT SENT TO LLM")
    print("=" * 100)
    print(context[:5000])
    print("=" * 100)

    # ------------------------------------------
    # Prompt
    # ------------------------------------------

    prompt = f"""
You are an AWS Solutions Architect.

Answer ONLY using the documentation.

Rules:

- Be concise.
- Prefer bullet points.
- Use conversation history.
- If answer is not found say:
  "I could not find this information in the documentation."
- Do not invent AWS knowledge.
- Do not mention chunk numbers.

Conversation:
{history_text}

Documentation:
{context}

Question:
{question}

Answer:
"""

    # ------------------------------------------
    # LLM
    # ------------------------------------------

    answer = ask_llm(prompt)

    # ------------------------------------------
    # Sources
    # ------------------------------------------

    if len(sources) > 0:

        answer += "\n\nSources:\n"

        unique_sources = list(
            dict.fromkeys(sources)
        )

        for source in unique_sources[:5]:

            answer += f"- {source}\n"

    # ------------------------------------------
    # Memory
    # ------------------------------------------

    add_message(
        "user",
        question
    )

    add_message(
        "assistant",
        answer
    )

    return answer