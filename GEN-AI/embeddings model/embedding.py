from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
load_dotenv()
embeddings=GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview",
    output_dimensionality=128
)
# vector=embeddings.embed_query("Hey I am finally learning GEN-AI")
text=[
    "Hello I am learning Gen Ai",
    "I want to be high earning Freelancer by combing fullstack development and gen ai ",
    "What is the roadmap and shortest way to do it"
]
vector=embeddings.embed_documents(text)
print(vector)
# print(vector)
# print(f"Vector Length: {len(vector)}")
# print(f"Sample Coordinates: {vector[:5]}")