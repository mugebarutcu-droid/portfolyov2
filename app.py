import database
from flask import Flask,render_template, abort 
app=Flask(__name__)
@app.route("/")
def homepage():
    return render_template("index.html")

@app.route("/project")
def projectpage():
    projects=database.all_project()
    return render_template("project.html",projects=projects)
@app.route("/contact")
def contactpage():
    return render_template("contact.html")


app.run(debug=True)




