from src.rag.rag_pipeline import ask_question

print("\nEnterprise Brain AI")
print("Type 'exit' to quit\n")

while True:

    question = input("Ask Question: ")

    if question.lower() == "exit":
        break

    answer = ask_question(question)

    print("\nAnswer:\n")
    print(answer)
    print("\n" + "=" * 80)