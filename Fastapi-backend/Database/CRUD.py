# @app.post("/posts")// creating a new post
# @app.get("/posts")//Reading or retrieving all the posts
# @app.get("/posts/{id}") // Reading or retrieving an individual post by an id
# @app.put("/posts/{id}") // Updating an existing or created post( you pass all of the fields to the api)
# @app.patch("/posts/{id}") //We can just send specific field we want to change
# @app.delete("/posts/{id}")// Deleting the post using id of that post

'''Since we are working with posts it makes to name all the URLs posts and using plural word(posts) which is a standard convemtion working with Apis 
If we are working with users, we will use users(not user)'''



