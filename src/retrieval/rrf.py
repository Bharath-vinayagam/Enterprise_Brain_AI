def reciprocal_rank_fusion(
    vector_docs,
    keyword_docs,
    k=60
):

    scores = {}

    for rank, doc in enumerate(vector_docs):

        scores[doc] = scores.get(doc, 0) + (
            1 / (k + rank)
        )

    for rank, doc in enumerate(keyword_docs):

        scores[doc] = scores.get(doc, 0) + (
            1 / (k + rank)
        )

    ranked = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        doc
        for doc, score in ranked
    ]