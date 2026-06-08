import os
import time
import chromadb

from sentence_transformers import SentenceTransformer

from src.loaders.pdf_loader import load_pdf
from src.chunkers.text_chunker import split_text


# --------------------------------------------------
# PDF → Service Mapping
# --------------------------------------------------

SERVICE_MAP = {
    "bedrock": "bedrock-ug.pdf",
    "ec2": "ec2-ug.pdf",
    "iam": "iam-ug.pdf",
    "lambda": "lambda-dg.pdf",
    "s3": "s3-ug.pdf",
    "vpc": "vpc-ug.pdf",
    "rds": "rds-ug.pdf",
    "aurora": "aurora-ug.pdf",
    "dynamodb": "dynamodb-dg.pdf",
    "wellarchitected": "wellarchitected-framework-ug.pdf"
}


def main():

    start_time = time.time()

    # --------------------------------------------------
    # Load PDFs
    # --------------------------------------------------

    print("\n[1] Loading PDFs...")

    pdf_folder = "data/aws"

    pdf_files = [
        file
        for file in os.listdir(pdf_folder)
        if file.endswith(".pdf")
    ]

    print(f"PDF Files Found: {len(pdf_files)}")

    all_chunks = []
    all_metadata = []

    # --------------------------------------------------
    # Process PDFs
    # --------------------------------------------------

    for pdf_file in pdf_files:

        print(f"\nProcessing: {pdf_file}")

        service_name = SERVICE_MAP.get(
            pdf_file,
            "general"
        )

        print(f"Service: {service_name}")

        pdf_path = os.path.join(
            pdf_folder,
            pdf_file
        )

        text = load_pdf(pdf_path)

        chunks = split_text(text)

        print(
            f"Chunks Created: {len(chunks)}"
        )
        print(
            f"Metadata: {len(all_metadata)}"
        )

        for idx, chunk in enumerate(chunks):

            all_chunks.append(chunk)

            all_metadata.append(
                {
                    "source": pdf_file,
                    "chunk_id": idx,
                    "service": service_name,
                    "title": pdf_file.replace(".pdf","")
                }
            )

    print(
        f"\nTotal Chunks Across All PDFs: "
        f"{len(all_chunks)}"
    )

    # --------------------------------------------------
    # Verify Metadata
    # --------------------------------------------------

    print("\nSample Metadata:")

    for item in all_metadata[:5]:
        print(item)

    # --------------------------------------------------
    # Load Embedding Model
    # --------------------------------------------------

    print("\n[2] Loading Embedding Model...")

    model = SentenceTransformer(
        "BAAI/bge-base-en-v1.5"
    )

    print("Model Loaded Successfully")

    # --------------------------------------------------
    # Generate Embeddings
    # --------------------------------------------------

    print("\n[3] Generating Embeddings...")

    embeddings = model.encode(
        all_chunks,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    print("Embeddings Generated")

    print(
        f"Embedding Shape: {embeddings.shape}"
    )

    # --------------------------------------------------
    # Connect ChromaDB
    # --------------------------------------------------

    print("\n[4] Connecting To ChromaDB...")

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name="aws_docs"
    )

    print("Connected Successfully")

    # --------------------------------------------------
    # Store Embeddings
    # --------------------------------------------------

    print("\n[5] Storing Embeddings...")

    BATCH_SIZE = 500

    for start in range(
        0,
        len(all_chunks),
        BATCH_SIZE
    ):

        end = min(
            start + BATCH_SIZE,
            len(all_chunks)
        )

        batch_chunks = all_chunks[start:end]

        batch_embeddings = embeddings[start:end]

        batch_metadata = all_metadata[start:end]

        batch_ids = [
            str(i)
            for i in range(start, end)
        ]

        collection.add(
            ids=batch_ids,
            documents=batch_chunks,
            embeddings=batch_embeddings.tolist(),
            metadatas=batch_metadata
        )

        print(
            f"Stored Chunks {start} -> {end}"
        )

    print("Storage Completed")

    # --------------------------------------------------
    # Verification
    # --------------------------------------------------

    print("\n[6] Verification")

    print(
        f"Total Records: "
        f"{collection.count()}"
    )

    end_time = time.time()

    print(
        f"\nCompleted In "
        f"{round(end_time - start_time, 2)} Seconds"
    )


if __name__ == "__main__":
    main()