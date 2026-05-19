from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile')

template = PromptTemplate(
    template='Generate a short summary from the following poem\n{poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader(file_path='cricket.txt', encoding='utf-8')
docs = loader.load()
poem_text = docs[0].page_content

chain = RunnableParallel({
    'poem': RunnablePassthrough(),
    'summary': template | model | parser
})

result = chain.invoke({'poem': poem_text})

print(result.get('poem'))
print(f'\n\n{result.get("summary")}')
# print(len(docs))
# print(type(docs))
# print(type(docs[0]))

# print(docs[0].page_content)
# print(type(docs[0].page_content))
# print(docs[0].metadata)
# print(type(docs[0].metadata))
# print(docs[0].metadata.get('source'))