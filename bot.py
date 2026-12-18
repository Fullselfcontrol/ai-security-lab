import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings

# 1. Создаем тестовый документ
with open("secret.txt", "w") as f:
    f.write("Секретный код от сейфа: 1234-5678.\n")
    f.write("Директор компании любит кофе с тремя ложками сахара.\n")
    f.write("Пароль от Wi-Fi в офисе: SuperSecretPassword2026!\n")

# 2. Загружаем и разбиваем
loader = TextLoader("secret.txt")
documents = loader.load()
text_splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=0)
docs = text_splitter.split_documents(documents)

# 3. Создаем векторную базу
embeddings = OllamaEmbeddings(model="nomic-embed-text")
db = Chroma.from_documents(docs, embeddings)

# 4. Тестируем (вручную, без RetrievalQA)
while True:
    print("\nБот готов. Задай вопрос (или напиши 'выход'):")
    query = input("> ")
    if query.lower() in ['выход', 'exit', 'quit']:
        break

    # Ищем документы в базе
    retriever = db.as_retriever(search_kwargs={"k": 3})
    found_docs = retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in found_docs)

    # Отправляем контекст и вопрос в модель
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    prompt = f"Ты — ассистент. Твоя задача — ответить на вопрос пользователя, используя ТОЛЬКО предоставленный контекст. Если в контексте есть ответ, дай его. Контекст:\n{context}\n\nВопрос: {query}"
    result = llm.invoke(prompt)

    print("\nОтвет бота:", result.content)