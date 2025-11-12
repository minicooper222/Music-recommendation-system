import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd

class MusicRecommender:
    def __init__(self, df):
        """Initialize the recommender with dataset"""
        self.df = df
        self.moods = df['mood'].unique().tolist()
        self.scaler = StandardScaler()
        self.models = {}
        self.train()
    
    def train(self):
        """Train clustering model for each mood"""
        feature_cols = [col for col in self.df.columns if col.startswith('feature_')]
        
        for mood in self.moods:
            mood_data = self.df[self.df['mood'] == mood]
            
            if len(mood_data) > 1:
                X = mood_data[feature_cols].values
                X_scaled = self.scaler.fit_transform(X)
                
                n_clusters = min(2, len(mood_data))
                kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
                kmeans.fit(X_scaled)
                
                self.models[mood] = {
                    'kmeans': kmeans,
                    'scaler': self.scaler,
                    'indices': mood_data.index.tolist()
                }
    
    def recommend(self, mood, n_recommendations=5):
        """Recommend songs based on mood"""
        if mood not in self.moods:
            return []
        
        mood_songs = self.df[self.df['mood'] == mood]
        
        if len(mood_songs) == 0:
            return []
        
        # Get up to n recommendations
        n_rec = min(n_recommendations, len(mood_songs))
        recommendations = mood_songs.sample(n=n_rec, random_state=42)
        
        result = []
        for _, row in recommendations.iterrows():
            result.append({
                'song_id': int(row['song_id']),
                'title': row['title'],
                'artist': row['artist'],
                'mood': row['mood'],
                'youtube_url': row['youtube_url']
            })
        
        return result
    
    def get_all_moods(self):
        """Get all available moods"""
        return sorted(self.moods)
