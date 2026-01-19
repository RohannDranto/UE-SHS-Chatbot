from flask import Flask, render_template, request, jsonify
import chatbot
import markdown  # Import markdown module
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.static_folder = 'static'

# Serve the chatbot frontend
@app.route('/')
def home():
    return render_template("index.html")  # Make sure index.html is inside "templates/"

# Chatbot API route
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()  # Get user message from frontend
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"response": "Please enter a message."})

    bot_response = chatbot.get_response(user_message)  # Get chatbot response

    # Convert bot response to Markdown
    bot_response_markdown = markdown.markdown(bot_response)

    return jsonify({"response": bot_response_markdown})

if __name__ == '__main__':
    app.run(debug=True)  # Run on http://127.0.0.1:5000




