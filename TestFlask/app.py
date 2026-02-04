#Created by Jacob
#Created 1/14/26

import custompython
from flask import Flask, render_template, render_template_string, request
app = Flask(__name__)
#from custompython import add2numbers
#from htmlpython import generate_complete_html_page

name = "Josh"
age = 25
hobbies = ["gameing", "coding", "hiking"]
hrs_per_hobby = [10, 20, 5]

# Home Page Route
@app.route("/")

# Load index page
def index():
#add2numbers(3, 5)
    this_body = """<body>
        <h1>Welcome to my webpage, heres my table</h1>

         <table border="1">
          <tr>
            <th>First</th>
            <th>header2</th>
        </tr>
          <tr>
            <td>Header</td>
            <td>header2</td>
        </tr>
    </body>"""
    head_section = """<head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width,initial-scale=1" />
        <title>conversions</title>
    </head>"""

    html = """<!doctype html>
<html lang="en">"""
    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug=True)
#return render_template_string(generate_complete_html_page(name, age, hobbies, hrs_per_hobby))
