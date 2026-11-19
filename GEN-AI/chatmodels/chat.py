from dotenv import load_dotenv
load_dotenv()

# Import the direct class instead of the universal initializer
from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
response=model.invoke("What is the earning potential of a person who is willing to put 7 hours a day for 30 months starts learning gen ai , fullstack and dsa and planning to start freelancing in fourth month and giving three months to learning  gen ai and fullstack and hoping to get a high paying remote job of nearly 100 k usd and freelancing earning ?")
print(response.content)
from langchain_openai import ChatOpenAI
model=ChatOpenAI(model="gpt-5.5")
response=model.invoke("What is the earning potential of a person who is willing to put 7 hours a day for 30 months starts learning gen ai , fullstack and dsa and planning to start freelancing in fourth month and giving three months to learning  gen ai and fullstack and hoping to get a high paying remote job of nearly 100 k usd and freelancing earning")
print(response)
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq

# Initializing Llama 3 via Groq's ultra-fast engine
model = ChatGroq(model="meta-llama/llama-prompt-guard-2-22m")

# Completed the prompt to focus on high-value B2B/Freelance AI projects
prompt = (
    "What is the best Generative AI approach to architect and build a minimum viable product (MVP) "
    "that can be sold to businesses or clients for more than $5,000 USD? Focus on high-value use cases "
    "like custom RAG pipelines, internal data agents, and automation workflows."
)

print("--- Querying Groq (Llama 3) ---")
response = model.invoke(prompt)
print(response.content)

from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
model=ChatMistralAI(model="mistral-small-latest",temeprature=0.1,max_tokens=100)
response=model.invoke("What is the best Generative AI approach to architect and build a minimum viable product (MVP)that can be sold to businesses or clients for ranges from 250 to 500usd , 500 to 1000usd and finally 1kusd plus ")
print(response.content)
# temperature -> close to zero means reasoning based less creative
# temperature-> close to 1 means more creatibve answer to your prompt 
# max_tokens -> To limit the output 

