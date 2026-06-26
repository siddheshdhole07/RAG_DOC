print("SCRIPT STARTED")
from langchain_community.document_loaders import PyPDFLoader

def document_loader (path):
    try:

        loader = PyPDFLoader(path) # loader -- pdf
        return loader.load() # 1 page ---

    except:

        return "File Not Found in the directory"
if __name__ == "__main__":
    documents = document_loader("comprehensive-clinical-nephrology.pdf")