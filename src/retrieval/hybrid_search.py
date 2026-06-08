from rank_bm25 import BM25Okapi


def build_bm25(chunks):

    tokenized_chunks = [
        chunk.lower().split()
        for chunk in chunks
    ]

    return BM25Okapi(tokenized_chunks)


def keyword_search(
    question,
    chunks,
    bm25,
    top_k=5
):

    tokens = question.lower().split()

    scores = bm25.get_scores(tokens)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        item[0]
        for item in ranked[:top_k]
    ]