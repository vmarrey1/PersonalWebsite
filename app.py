from flask import Flask, render_template, jsonify

app = Flask(__name__)

PROJECTS = [
    {
        "title": "Project One",
        "description": "A full-stack web application for task management with real-time collaboration features.",
        "technologies": ["Python", "Flask", "JavaScript", "PostgreSQL"]
    },
    {
        "title": "Project Two",
        "description": "Machine learning model for sentiment analysis on social media data.",
        "technologies": ["Python", "TensorFlow", "Pandas", "Docker"]
    },
    {
        "title": "Project Three",
        "description": "Mobile-first e-commerce platform with secure payment integration.",
        "technologies": ["React", "Node.js", "MongoDB", "Stripe"]
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/projects')
def get_projects():
    return jsonify(PROJECTS)

if __name__ == '__main__':
    app.run(debug=True)
