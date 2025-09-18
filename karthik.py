from flask import Flask, render_template

app = Flask(__name__)   

@app.route('/')
def home():
    students = ['Karthik','Sreehan', 'Karna']
    return render_template('index.html', students=students)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/awards')
def awards():
    return render_template('awards.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)