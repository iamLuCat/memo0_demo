from flask import Flask, render_template, request, jsonify
from app import PersonalizedBot
import logging

# Configure Flask logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)

# Initialize Bot
# Note: Ideally we should use a singleton or connection pool if scaling,
# but for this demo a single global instance works.
bot = PersonalizedBot()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_id = data.get('user_id')
        message = data.get('message')

        if not user_id or not message:
            return jsonify({"error": "Missing user_id or message"}), 400

        # Chat with bot
        reply, context = bot.chat(user_id, message)
        
        return jsonify({
            "reply": reply,
            "context": context
        })
    except Exception as e:
        app.logger.error(f"Error processing chat: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/memories', methods=['GET'])
def get_memories():
    try:
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({"error": "Missing user_id"}), 400

        memories = bot.memory.get_all(user_id=user_id)
        
        # Handle dict response from mem0 (fix for previous issue)
        if isinstance(memories, dict) and "results" in memories:
            memories = memories["results"]
            
        return jsonify({"memories": memories})
    except Exception as e:
        app.logger.error(f"Error fetching memories: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Server starting at http://localhost:5001")
    app.run(debug=True, port=5001)
