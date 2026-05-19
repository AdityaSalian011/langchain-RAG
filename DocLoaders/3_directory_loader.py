from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.load()

print(type(docs))
print(len(docs))

print(docs[0].page_content)
print(docs[0].metadata)

print(docs[325].page_content)
print(docs[325].metadata)

print(docs[348].page_content)
print(docs[348].metadata)