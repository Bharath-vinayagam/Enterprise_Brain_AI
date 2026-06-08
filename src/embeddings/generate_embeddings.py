from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

print("Loading PDF...")

reader = PdfReader("data/aws/ec2-ug.pdf")

text = ""

# Use only 20 pages for testing
for page in reader.pages[10:30]:
    extracted = page.extract_text()

    if extracted:
        text += extracted

print(f"Characters Loaded: {len(text)}")

# Chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_text(text)

print(f"Chunks Created: {len(chunks)}")

print("\nLoading Embedding Model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

print("Generating Embeddings...")

embeddings = model.encode(chunks)

print("\nEmbedding Shape:")
print(embeddings.shape)

print("\nFirst 10 Values of First Embedding:")
print(embeddings[0][:10])