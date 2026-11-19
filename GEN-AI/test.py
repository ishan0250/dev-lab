import os
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Initialize the free Gemini 3.5 Flash model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# 2. Ask it a test question
print("Sending a message to Gemini...")
response = llm.invoke("Give me a 1-sentence joke about a programmer who forgets to save code.")

# 3. Print out the result
print("\nGemini's Response:")
print(response.content)