# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# load_dotenv()
# from langchain_google_genai import ChatGoogleGenerativeAI

# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
# prompt=PromptTemplate.from_template(
    
# )
# response=model.invoke("Hello")
# print(response.content)
#To create an efficient prompt template we should use another logical ai like claude We should tell that ai the task and genreate template from there, when we want our ai tool to to do a specific task again gain and again , it is very inefficiebnnt ot typpe promppt for evry entry like here i want to extract info about the movie mentioned in this paragraph ,what i can do id generate a prompt template which can be used for a large number of these kinds of paragraphs.
#Prompt templates and structured output 
# Slide 1:
# CineSage Analytics is a media intelligence company that helps streaming platforms and production houses organize and analyze large volumes of movie data.   Every day, the company receives:   Movie descriptions   Press releases   Blog articles   
# Slide 2:
# But the problem is:
# The information is messy.
# It's unstructured.
# And it comes in long paragraphs.   
# Slide 3:
# Streaming platforms require structured movie metadata, yet most incoming data arrives as messy paragraphs. Extracting it manually is time-consuming, expensive, error-prone, and difficult to scale.   
# Slide 4:
# CineSage wants to build an AI-powered tool that:   
# Takes a raw paragraph about a movie   
# Extracts important structured information   
# Generates a clean summary   
# Returns it in JSON format   
# Stores it in their database   
# Todays task :- 3 movies   
# Paragraph:   
# Interstellar is a visually stunning science fiction epic directed by Christopher Nolan. Released in 2014, the film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. The story revolves around a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity as Earth faces environmental collapse. The movie was widely appreciated for its emotional depth, scientific accuracy, and Hans Zimmer's powerful soundtrack. It holds a rating of 8.6 on IMDb and is often considered one of the greatest sci-fi films of the 21st century.
# from dotenv import load_dotenv
# load_dotenv()
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_google_genai import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# prompt=ChatPromptTemplate.from_messages(
#     [("system","You are an expert movie analyst. Extract title, release year, director, cast, genre, ratings, and write a concise 2-sentence summary."),
#     ("human","Here is the movie information:\n{movie_paragraph}")
#     ])
# chain=prompt|model
# movie_text="Interstellar is a visually stunning science fiction epic directed by Christopher Nolan. Released in 2014, the film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. The story revolves around a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity as Earth faces environmental collapse. The movie was widely appreciated for its emotional depth, scientific accuracy, and Hans Zimmer's powerful soundtrack. It holds a rating of 8.6 on IMDb and is often considered one of the greatest sci-fi films of the 21st century."
# response=chain.invoke({"movie_paragraph":movie_text})
# print(response.content)
# import os
# from pathlib import Path
# from dotenv import load_dotenv

# # Explicitly target the .env file in the Cinesage directory
# env_path = Path(__file__).resolve().parent / ".env"
# load_dotenv(dotenv_path=env_path)

# from langchain_core.prompts import ChatPromptTemplate
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Fetch the key from the environment
# api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

# # Pass the key explicitly to ChatGoogleGenerativeAI
# model = ChatGoogleGenerativeAI(
#     model="gemini-3.8-flash",
#     google_api_key=api_key
# )

# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert movie analyst. Extract title, release year, director, cast, genre, ratings, and write a concise 2-sentence summary."),
#     ("human", "Here is the movie information:\n{movie_paragraph}")
# ])

# chain = prompt | model

# movie_text = "Interstellar is a visually stunning science fiction epic directed by Christopher Nolan. Released in 2014, the film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. The story revolves around a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity as Earth faces environmental collapse. The movie was widely appreciated for its emotional depth, scientific accuracy, and Hans Zimmer's powerful soundtrack. It holds a rating of 8.6 on IMDb and is often considered one of the greatest sci-fi films of the 21st century."

# response = chain.invoke({"movie_paragraph": movie_text})
# # print(response.content)
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the Cinesage folder
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Initialize model
model = ChatGoogleGenerativeAI(model="gemini-3.8-flash")

# 2. Update prompt instructions to write a blog post
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an engaging film blogger. Write a short, creative blog post reviewing the movie details provided. Include a catchy headline, key facts, an overview, and a final verdict."),
    ("human", "Here is the movie information:\n{movie_paragraph}")
])

chain = prompt | model

movie_text = """
Interstellar is a visually stunning science fiction epic directed by Christopher Nolan. Released in 2014, the film stars Matthew McConaughey, Anne Hathaway, Jessica Chastain, and Michael Caine. The story revolves around a group of astronauts who travel through a wormhole near Saturn in search of a new home for humanity as Earth faces environmental collapse. The movie was widely appreciated for its emotional depth, scientific accuracy, and Hans Zimmer's powerful soundtrack. It holds a rating of 8.6 on IMDb and is often considered one of the greatest sci-fi films of the 21st century.
"""

response = chain.invoke({"movie_paragraph": movie_text})

# 3. Clean extraction: extract string content directly without signatures or metadata
if isinstance(response.content, list):
    blog_content = "".join([block.get("text", "") for block in response.content if isinstance(block, dict)])
else:
    blog_content = response.content

print(blog_content)
