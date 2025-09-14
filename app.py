from flask import Flask 
app = Flask( name )

@app.get("/") 
def hello():
    return "Hello CI/CD!", 200

if  name == " main ": 
    app.run(host="0.0.0.0", port=8080)
