from flask import Flask, request, jsonify
from flask_cors import CORS
from dataset import create_dataset
from ml_recommendations import MusicRecommender

app = Flask(__name__, template_folder="../frontend", static_folder="../frontend")
CORS(app)

# Initialize dataset and recommender
df = create_dataset()
recommender = MusicRecommender(df)

@app.route('/')
def home():
    return jsonify({'message': 'Music Recommendation API is live!'})

@app.route('/api/moods', methods=['GET'])
def get_moods():
    moods = recommender.get_all_moods()
    return jsonify({'moods': moods})

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    mood = data.get('mood', '').lower()
    n_recommendations = data.get('n_recommendations', 5)
    
    if not mood:
        return jsonify({'error': 'Mood is required'}), 400
    
    recommendations = recommender.recommend(mood, n_recommendations)
    
    if not recommendations:
        return jsonify({'error': f'No songs found for mood: {mood}'}), 404
    
    return jsonify({'recommendations': recommendations})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

from flask import render_template

@app.route('/dashboard')
def dashboard():
    return render_template('index.html')


if __name__ == '__main__':
    print("🎵 Starting Music Recommendation System...")
    print("Available moods:", recommender.get_all_moods())
    print("Server running on http://localhost:5000")
    app.run(debug=True, port=5000)
