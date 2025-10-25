from flask import Flask, render_template, request, jsonify, session
from app.game_engine import GameEngine
import os

app = Flask(__name__)
app.secret_key = 'ai-adventure-game-secret-key-123'

# Initialize game engine
game_engine = GameEngine()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_game', methods=['POST'])
def start_game():
    path_choice = int(request.json['path'])
    session['game_active'] = True
    result = game_engine.start_game(path_choice)
    return jsonify(result)

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    challenge = request.json['challenge']
    answer = request.json['answer']
    
    result = game_engine.process_answer(challenge, answer)
    return jsonify(result)

@app.route('/game_state')
def get_game_state():
    return jsonify(game_engine.get_game_state())

@app.route('/restart')
def restart_game():
    global game_engine
    game_engine = GameEngine()
    session['game_active'] = False
    return jsonify({'message': 'Game restarted!'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)