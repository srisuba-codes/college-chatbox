from flask import Flask, render_template, request, jsonify
import json, random, difflib

app = Flask(__name__)

with open('intents.json') as f:
    data = json.load(f)

def get_response(user_msg):
    user_msg = user_msg.lower()
    best_score = 0
    best_reply = "Sorry, puriyala. Exams, fees, library pathi kelu."
    for intent in data['intents']:
        for pattern in intent['patterns']:
            score = difflib.SequenceMatcher(None, user_msg, pattern.lower()).ratio()
            if score > best_score:
                best_score = score
                best_reply = random.choice(intent['responses'])
    if best_score < 0.3:
        return "Sorry, puriyala. Exams, fees, library pathi kelu."
    return best_reply

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json.get('message')
    return jsonify({'reply': get_response(msg)})

if __name__ == '__main__':
    app.run(debug=True)