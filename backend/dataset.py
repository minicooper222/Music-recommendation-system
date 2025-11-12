import pandas as pd
import numpy as np

def create_dataset():
    """Create a dataset of songs with mood tags and audio features"""
    
    songs_data = {
        'song_id': range(1, 21),
        'title': [
            'Sunshine Day', 'Feel the Energy', 'Midnight Blues', 'Peaceful Mind',
            'Lost in Thoughts', 'Love Vibes', 'Deep Focus', 'Morning Burst',
            'Tears and Rain', 'Calm Ocean', 'Heartfelt Moments', 'Laser Vision',
            'Sweet Dreams', 'Workout Pump', 'Silent Night', 'Epic Journey',
            'Soft Whispers', 'Thunder Rush', 'Eternal Smile', 'Zen Mode'
        ],
        'artist': [
            'The Happies', 'Energy Band', 'Blue Notes', 'Zen Masters',
            'Deep Thinkers', 'Love Story', 'Focus Flow', 'Morning Crew',
            'Rain Singers', 'Ocean Waves', 'Heart Strings', 'Laser Team',
            'Dream Makers', 'Fitness Beats', 'Night Owls', 'Epic Sounds',
            'Whisper Clouds', 'Thunder Storm', 'Smile Project', 'Zen Studio'
        ],
        'mood': [
            'happy', 'energetic', 'sad', 'calm', 'melancholic',
            'romantic', 'focus', 'happy', 'sad', 'calm',
            'melancholic', 'energetic', 'romantic', 'energetic', 'calm',
            'focus', 'romantic', 'energetic', 'happy', 'calm'
        ],
        'youtube_url': [
            'https://www.youtube.com/watch?v=MeH3OdgGHso&list=RDMeH3OdgGHso&start_radio=1',
            'https://www.youtube.com/watch?v=hgSsQiI48uo&list=RDhgSsQiI48uo&start_radio=1',
            'https://www.youtube.com/watch?v=uLGJPh6Mmd4&list=RDuLGJPh6Mmd4&start_radio=1',
            'https://www.youtube.com/watch?v=dLA4BD8rFOo&list=RDdLA4BD8rFOo&start_radio=1',
            'https://www.youtube.com/watch?v=D4vbcjl2HPE&list=RDD4vbcjl2HPE&start_radio=1',
            'https://www.youtube.com/watch?v=DLNNM7vsv6c&list=RDDLNNM7vsv6c&start_radio=1',
            'https://www.youtube.com/watch?v=GLASrUS44tE&list=RDGLASrUS44tE&start_radio=1',
            'https://www.youtube.com/watch?v=Hw2FhPweS4E&list=RDHw2FhPweS4E&start_radio=1',
            'https://www.youtube.com/watch?v=I_djSBsTrdw&list=RDI_djSBsTrdw&start_radio=1',
            'https://www.youtube.com/watch?v=ViVLyNskoJk&list=RDViVLyNskoJk&start_radio=1',
            'https://www.youtube.com/watch?v=cnDqcK3rwMY&list=RDcnDqcK3rwMY&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1',
            'https://www.youtube.com/watch?v=JO1GL3xFSLM&list=RDJO1GL3xFSLM&start_radio=1'
        ]
    }
    
    # Create audio features (7 features for each song)
    np.random.seed(42)
    features = np.random.rand(20, 7)
    
    # Adjust features based on mood to create realistic clustering
    mood_indices = {
        'happy': [0, 7, 18],
        'energetic': [1, 11, 13, 17],
        'sad': [2, 8],
        'calm': [3, 9, 14, 19],
        'melancholic': [4, 10],
        'romantic': [5, 12, 16],
        'focus': [6, 15]
    }
    
    for mood, indices in mood_indices.items():
        for idx in indices:
            if mood == 'happy':
                features[idx] = [0.9, 0.8, 0.7, 0.2, 0.3, 0.8, 0.9]
            elif mood == 'energetic':
                features[idx] = [0.95, 0.9, 0.8, 0.1, 0.2, 0.95, 0.85]
            elif mood == 'sad':
                features[idx] = [0.2, 0.3, 0.4, 0.8, 0.7, 0.3, 0.2]
            elif mood == 'calm':
                features[idx] = [0.3, 0.2, 0.5, 0.9, 0.85, 0.2, 0.3]
            elif mood == 'melancholic':
                features[idx] = [0.4, 0.3, 0.5, 0.75, 0.8, 0.25, 0.2]
            elif mood == 'romantic':
                features[idx] = [0.7, 0.6, 0.8, 0.65, 0.7, 0.9, 0.6]
            elif mood == 'focus':
                features[idx] = [0.6, 0.5, 0.7, 0.4, 0.3, 0.7, 0.85]
    
    df = pd.DataFrame(songs_data)
    
    # Add feature columns
    for i in range(7):
        df[f'feature_{i}'] = features[:, i]
    
    return df

if __name__ == '__main__':
    df = create_dataset()
    print(df.head())
    print(f"\nDataset shape: {df.shape}")
    print(f"\nMoods: {df['mood'].unique()}")
