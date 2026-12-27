# Importing fastapi
from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
#creating instance of fastapi

app=FastAPI()

#defining class- representing schema of our post
class Post(BaseModel):
    title:str
    content:str
    # creating optional properties
    published:bool=True # If the user doesnt provide us a value we will use the default value
    
    #Lets create another field instead of giving it a default value if the user doesnt give us any value we set it to none
    rating:Optional[int]=None


# my_post=[{"title":"Title of post 1", "content":"Content of post 1",}]
# When we save a piece of information withina database , it creates an uniwue identifier(an ID) , now here since there is no Id, However its going to create issues (so that we can uniquely refrence items in this array (to perform put,get,patch))

#  Also I am going to hardcode one entry because everytime we cahnge our code , hit save and refresh its going to clear this out

my_posts=[{"title":"Title of post 1", "content":"Content of post 1","id":1},{"title":"Favourite Food","content":"Aloo paratha with butter","id":2}]

@app.get("/")
async def root():
    return {"message": "Hello Ishansh- welcome to your api"}
#These three lines of code are known as path operations or routes
'''
# @app.get("/") — The path operation decorator. It tells FastAPI:   "Whenever someone sends an HTTP GET request to the URL path / (the root of your server, like [http://127.0.0.1:8000/](http://127.0.0.1:8000/)), run the function right below this line." (Same idea as app.get("/", (req, res) => ...) in Express.js.)

#async def root(): — The path operation function. It defines the code that runs when that URL is hit. The function name (root) can be anything descriptive (like get_posts or home)—FastAPI doesn't care about the name itself, only the decorator above it.

#return {"message": "Hello World"} — The response. You return a normal Python dictionary, and FastAPI automatically converts it into JSON and sends it back to the client (browser or Postman) with a 200 OK status code.

(In FastAPI terminology, the path is "/", the operation is get, and the combination is called a path operation—most other frameworks just call it a route.)

2. What are Decorators (@)?
In Python, a decorator is a wrapper that adds extra behavior to a function without modifying the function's own code. You spot it by the @ symbol placed right above a def line.

What @app.get("/") actually does: Behind the scenes, it takes your root function and registers it inside app's internal routing table, linking ("GET", "/") -> root. When a request hits your server, FastAPI looks up that table and calls root().

Why we use them: Without decorators, you'd have to manually write messy registration calls (like app.add_route("/", root, methods=["GET"])) after every function. Decorators keep the URL and the function that handles it glued right next to each other, which is much easier to read.

Where else you'll see them: All over Python backends—defining routes (@app.post, @app.put, @app.delete), marking database/auth hooks, caching, logging, or timing functions.

3. What is async?
async marks a function as asynchronous, meaning it can pause while waiting for something slow—without freezing the entire server for everyone else.

Think of a restaurant waiter (your server):

Normal (def — synchronous): The waiter takes Table 1's order, walks to the kitchen, and stands there staring at the stove for 10 minutes until the food is ready before even taking Table 2's order.

Async (async def — asynchronous): The waiter takes Table 1's order, hands it to the kitchen, and while the food is cooking, immediately walks over to serve Table 2 and Table 3. When Table 1's food is ready, the waiter comes back and delivers it.

In a backend API, the "waiting for the kitchen" parts are I/O operations—like querying a database, calling an external LLM/API, or reading a file.

Quick rule of thumb for this course:

Use async def if you are calling something with await inside the function (like an async database driver or an async HTTP client).

Use plain def if you are doing normal synchronous work (like standard SQLAlchemy sessions in the 2021 course). FastAPI automatically runs plain def functions in a separate threadpool so they still won't block your server.
'''
# This function is no diffrent than any other pyhton function and async keyword is optional here
# @app.get("/")
# def get_user():
#     return {"message":"Hello Mate"}

# the function name( name itself doesn't matter) should be descriptive as possible. For example
# @app.get("/")
# def login_user():
#     return {"message":"Hello Mate"}
# With this function u can perfrom any kind of logic and whatever we return here is going to be the data that gets sent back to the user

#"/"- root path
#"/login"- its just the url we want to go to
#"/posts/liked"- the posts we have liked so its easy lets not complicate here


# lets create a path opeartion for retrieving posts
# @app.get("/posts")
# def get_posts():
#     return{"data":"This is your post"}

# now there is one thing - anytime we send  a request to our fastapi server it will go down the list of path operations and will find first match
#Anytime you work in a browser , your browser always bsends a get method by default- request='get'method and url='/'
# For example if i write like this
# @app.get("/posts")
# def get_posts():
#     return{"data":"This is your post"}

# @app.get("/")
# async def root():
#     return {"message": "Hello Ishansh- welcome to your api"}

# And I refresh my page the bowser as alsways will send dafult get request for root url and this take me to root url and display hello Ishansh....

# In post request we send data to our api server for creating things and the api server will send back the required data 

# we will practice on postman 


# Creating a simple post request
# @app.post("/createposts")
# def create_posts():
#     return{"Message":"Post successfully created"}

# @app.post("/createposts")
# def create_posts(payload:dict=Body(...)):
#     print(payload)
#     return{"new_post":f"title {payload["title"]} content {payload["content"]}"}

# we have imported body from fastapi.params what it will do its going to extract all the fields from body and basically convert into a pyhton dictioniary and store in this variable named payload.
# - Body(...): Tells FastAPI to look inside the incoming HTTP request's body (the JSON you sent from Postman), extract all the fields, and pass them in. The ... (ellipsis) just means this body is required.


# Why we need Schema?
#Its a pain to get all the values from the body ,we have to extract each one individually and the client can send any arbitrary data for example to create a post i want title, content and nothing else, i dont want any extra data and on top of that data isnt getting validated what if its blank title , so we have to validate. We want the user to send data in a schema we expect. Frontend should send data according to that schema to the APi otherwise my Api server will give an error-simple

# Todo that we use a library -pydantic
# title str, content str - we will define a class above
# @app.post("/posts")
# def create_posts(new_post:Post):
#     print(new_post)# stores the data in pydantic model
#     print(new_post.title)
#     print(new_post.content)
#     print(new_post.published)
#     print(new_post.rating)
#     # Converting pydantic model into a dictioniary
#     print(new_post.model_dump())
#     # return {"data": "new post"}
#     return {"data":new_post}
    # Showimng data in the form of python dictioniary in postman

# This method automatically extracted all of that data for us 
# If i go to the postman and deelete title field it will give an value missing error 

# if you look at our code ,we are not doing anyhting with data weare posting we are not actually saving the post , we are just printing it send it back to user.
# Thts not how real application works I want to save these posts(ideally in a database- not right now but later, for now lets save it in memory by creating an array)

@app.get("/posts")
def get_posts():
    return{"data":my_posts}

# JSON also has a concept arrays so there will be no issue here 
# Changing create_posts() path operation so that it can store new posts in my_post array
# @app.post("/posts")
# def create_posts(post:Post):
#     print(post)# pydantic model
#     print(post.model_dump()) 
#     my_posts.append(post.model_dump())
#     return{"data":post}
# my_posts array is an array of dictionairy so we can simply convert new post into dixtioniary an append , however, there is an issue , we need to ahve an id for every entry (database does that), so we are not working with databases right now so we can generate a random number
@app.post("/posts")
def create_posts(post:Post):
    post_dict=post.model_dump()
    post_dict["id"]=randrange(1,10000000000)
    my_posts.append(post_dict)
    return{"data":post_dict}
#sending back most newly created post including brand new id