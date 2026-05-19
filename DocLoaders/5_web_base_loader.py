from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv


load_dotenv()

model1 = ChatGroq(model='llama-3.3-70b-versatile')
model2 = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

template1 = PromptTemplate(
    template='Generate a short summary from the following text\n{text}',
    input_variables=['text']
)

template2 = PromptTemplate(
    template='Generate 5 common question answers from the following text\n{text}',
    input_variables=['text']
)

parser = StrOutputParser()

url = 'https://www.amazon.in/Apple-Bluetooth-Headphones-Personalised-Effortless/dp/B0DGJLL7V1/ref=s9_acsd_al_ot_c2_x_0_t?_encoding=UTF8&pf_rd_m=A21TJRUUN4KGV&pf_rd_s=merchandised-search-19&pf_rd_r=229S5ACDN381GMRZ71A5&pf_rd_p=a576b225-f734-43c9-b385-867639276c0e&pf_rd_t=&pf_rd_i=78382736031'
loader = WebBaseLoader(web_path=url)
docs = loader.load()

chain = RunnableParallel({
    'summary': template1 | model2 | parser,
    'quiz': template2 | model1 | parser
})

result = chain.invoke({'text': docs[0].page_content})

print(result.get('summary'))
print(result.get('quiz'))
# print(len(docs))

# print(docs[0].page_content)
# print(docs[0].metadata)