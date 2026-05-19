from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0,

)

text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what’s possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.
"""

loader = PyPDFLoader(file_path='dl-curriculum.pdf')
docs = loader.lazy_load()

# result = splitter.split_text(text)
result = splitter.split_documents(docs)

print(len(result))
print(result[0].page_content)


## Pros
### Splits text based on the structure of the data
### \n\n (para) => \n (sentence) ' ' (words) '' (char)
### Continuously splits text until reduced text is below chunk size