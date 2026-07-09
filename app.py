from flask import Flask
##here we are importing the flask class from the flask module

app = Flask(__name__)
#flask is the class and app is the object argument name tells flask where our progrm leaves so as it can find resoures if needed

@app.route("/")
#ths is called the decorator its a way to connect a function tells flask when a user vists the url slash run the function it returnsa function


#function
def hello():
    return "Hello, Welcome!"

@app.route("/services")
def service():
    return "version 1 work in progress"

#instead of printing it inthe terminal flask sends the strings back to usr browser
#when creating flask application we dont want to run the server immmediatly we use

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=8080)

#if this file is runned directly start the flask server if the file is imported somewhere else  dont start it
# we also have app.run(debug=True) it auto restarts when we make changes
#app.run(host="0.0.0.0",port=8080) this helps listen on all network interface not just localhost