"""
Flask Application for Week 06 Deployment Lab
This application demonstrates a deployable Flask web application
"""
from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.config['DEBUG'] = True

# Simple in-memory data store for demonstration
tasks = [
    {'id': 1, 'title': 'Learn Flask', 'completed': False},
    {'id': 2, 'title': 'Deploy to PythonAnywhere', 'completed': False}
]

@app.route('/')
def home():
    """Home page route"""
    return render_template('index.html', current_time=datetime.now())

@app.route('/about')
def about():
    """About page route"""
    return render_template('about.html')

@app.route('/tasks')
def view_tasks():
    """Display all tasks"""
    return render_template('tasks.html', tasks=tasks)

@app.route('/tasks/add', methods=['POST'])
def add_task():
    """Add a new task"""
    data = request.get_json()
    new_task = {
        'id': max([t['id'] for t in tasks]) + 1 if tasks else 1,
        'title': data.get('title', 'Untitled'),
        'completed': False
    }
    tasks.append(new_task)
    return jsonify({'status': 'success', 'task': new_task}), 201

@app.route('/status')
def status():
    """API endpoint for system status"""
    return jsonify({
        'status': 'online',
        'timestamp': datetime.now().isoformat(),
        'tasks_count': len(tasks)
    })

@app.route('/api/health')
def health_check():
    """Health check endpoint for deployment verification"""
    return jsonify({
        'health': 'ok',
        'environment': os.environ.get('PYTHONANYWHERE_DOMAIN', 'local'),
        'version': '1.0.0'
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html', error=str(error)), 500

if __name__ == '__main__':
    # This runs only in development
    app.run(host='127.0.0.1', port=5000, debug=True)
