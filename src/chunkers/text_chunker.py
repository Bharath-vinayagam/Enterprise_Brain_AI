from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_text(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    return splitter.split_text(text)

if __name__ == "__main__":

    from src.loaders.pdf_loader import load_pdf

    pdf_path = "data/aws/ec2-ug.pdf"

    text = load_pdf(pdf_path)

    print(f"\nTotal Characters: {len(text)}")

    chunks = split_text(text)

    print(f"\nTotal Chunks Created: {len(chunks)}")

    print("\nFirst Chunk:\n")
    print(chunks[0])

    print("\n" + "=" * 80)

    print("\nSecond Chunk:\n")
    print(chunks[1])