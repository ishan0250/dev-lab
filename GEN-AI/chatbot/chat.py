'''from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
messages=[]
print("-----------Welecome,Type 0 to exit the application---------")
while True:
    prompt=input("YOU :")
    messages.append(prompt)
    if prompt=="0":
        break
    response=model.invoke(messages)
    messages.append(response.content)
    print("Bot:",response.content)    '''
# like this we are increase the the size of input each time because we are maintianing the human message and ai message in same variable and looping over it which is increassing our time token , cost .
# Moreover , short term memory doesn't remenber anything from last conversation, so not scalable and useful at all
#by storing both the ai response and human messages in a single list hinders role seperation 
# Just raw strings ->  weak coversation structure
#memory keeps growing infinitely
#will hit the token limit 
#each time chatbot will read the whole chat history and then answer 
#Api costs increase over time.So we have to use something known as messages 

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
print("Choose your AI mode")
print("Press 1 for funny mode")
print("Press 2 for freelancer mode")
print("Press 3 for angry mode")
choice=int(input("Tell your choice:- "))
if choice==1:
    mode="You area funny AI agent"
elif choice==2:
    mode="You are a experienced gen ai and fullstack developer and freelancer"
else:
    mode="You are an angry Ai agent . Respond agggressively and impatiently"
messages=[
    SystemMessage(content=mode)
]
while True:
    prompt = input("YOU : ")
    
    if prompt.strip() == "0":
        break
        
    messages.append(HumanMessage(content=prompt))
    
    response = model.invoke(messages)
    
    # Extract clean text string from response.content
    bot_text = response.content[0]["text"] if isinstance(response.content, list) else response.content
    
    messages.append(AIMessage(content=bot_text))
    
    print("BOT :", bot_text)
print (messages)
#chat prompt templates will be more efficient way         
 