from sentence_transformers import CrossEncoder

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

def rerank(
    question,
    chunks,
    top_k=5
):

    pairs = [
        (question, chunk)
        for chunk in chunks
    ]

    scores = reranker.predict(
        pairs
    )

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        item[0]
        for item in ranked[:top_k]
    ]