print("SCRIPT STARTED")
from loder import document_loader
print("1 - loader imported")

from text_splitter import text_split
print("2 - text_spliter imported")
from embedding import embed
print("3 - embedding imported")
if __name__ == "__main__":
     print("4 - entered main block")
     documents = document_loader("comprehensive-clinical-nephrology.pdf")
     print ("Documents loaded successfully")
     chunks = text_split (documents)
     print ("Created the chunks successfully")
     r=embed (chunks)
     print(r)
