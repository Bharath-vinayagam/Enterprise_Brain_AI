from pypdf import PdfReader
import os

folder = "data/aws"

for file in os.listdir(folder):

    if file.endswith(".pdf"):

        reader = PdfReader(
            os.path.join(folder, file)
        )

        print(
            file,
            len(reader.pages)
        )