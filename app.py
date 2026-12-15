from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works.</p>"
@app.route("/about")   
def about():
    return "<h1>About College FAQ Helper</h1><p> built by Cindhuja.</p>"

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/login")
def login():
    return """
    <h1>Student Login</h1>

    <form>
        <label>Student Name:</label><br>
        <input type="text" placeholder="CINDHU"><br><br>

        <label>Email:</label><br>
        <input type="email" placeholder="123@gmail.com"><br><br>

        <label>Password:</label><br>
        <input type="password" placeholder="123456"><br><br>

        <button type="submit">Login</button>
    </form>

    <br>
    <a href="/">Back to Home</a>
    """
