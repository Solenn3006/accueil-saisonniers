from flask import Flask, render_template, request, jsonify
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_input = request.json['message']
        # Process the message and generate a response
        response = generate_response(user_input)
        return jsonify({'response': response})
    except Exception as e:
        logging.error(f"Error in chat endpoint: {e}")
        return jsonify({'error': 'An error occurred while processing your request.'}), 500

def generate_response(message):
    # Placeholder for chatbot logic
    return f'You said: {message}'

if __name__ == '__main__':
    app.run(host='0.0.0.0')