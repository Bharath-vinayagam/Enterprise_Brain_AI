def rewrite_question(question, history):

    if len(history) == 0:
        return question

    followup_words = [
        "it",
        "them",
        "that",
        "those",
        "this",
        "they"
    ]

    lower_question = question.lower()

    is_followup = any(
        word in lower_question
        for word in followup_words
    )

    if not is_followup:
        return question

    previous_user_questions = [

        msg["content"]

        for msg in history

        if msg["role"] == "user"
    ]

    if len(previous_user_questions) == 0:
        return question

    previous_question = previous_user_questions[-1]

    rewritten = (
        previous_question +
        " " +
        question
    )

    return rewritten