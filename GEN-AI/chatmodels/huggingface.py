from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

# 1. Load the token automatically from your .env file into system memory
load_dotenv()

# 2. Setup the endpoint (LangChain automatically searches for HUGGINGFACEHUB_API_TOKEN)
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1"
)

# 3. Wrap it for clean standard conversational outputs
model = ChatHuggingFace(llm=llm)

# 4. Invoke and display results
response = model.invoke("What is the fastest way to start freelancing in generative ai and fullstack?")
print(response.content)
