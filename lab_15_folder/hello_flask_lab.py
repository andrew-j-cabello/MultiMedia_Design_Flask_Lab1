
from flask import Flask, render_template, send_file

app = Flask(__name__)



@app.route('/')

# Previous Task 2
def hello():
    st1 = "<p>Student 1. : SQL</p>"
    st2 = "<p>Student 2. : HTTP</p>"
    st3 = "<p>Student 3. : ROM</p>"
    return st1 + st2 + st3 


#Task 3
@app.route('/Andrew')
def t_test():
    return render_template('template.html') 

