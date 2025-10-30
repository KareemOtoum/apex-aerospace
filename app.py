from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/index.html')
def home2():
    return render_template("index.html")

@app.route("/AboutUs.html")
def about_us():
    return render_template("AboutUs.html")

@app.route('/JoinUs.html')
def join_us():
    return render_template("JoinUs.html")

@app.route("/ContactUs.html")
def contact_us():
    return render_template("ContactUs.html")

if __name__ == '__main__':
    app.run(debug=False)
