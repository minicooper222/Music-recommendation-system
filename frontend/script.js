const API_URL = 'http://localhost:5000/api';
let currentSong = null;

// Load moods on page load
document.addEventListener('DOMContentLoaded', () => {
    loadMoods();
});

async function loadMoods() {
    try {
        console.log("[v0] Loading moods from API...");
        const response = await fetch(`${API_URL}/moods`);
        const data = await response.json();
        
        const moodsGrid = document.getElementById('moodsGrid');
        moodsGrid.innerHTML = '';
        
        data.moods.forEach(mood => {
            const card = document.createElement('div');
            card.className = 'mood-card';
            card.textContent = mood;
            card.onclick = () => selectMood(mood, card);
            moodsGrid.appendChild(card);
        });
        
        console.log("[v0] Moods loaded:", data.moods);
    } catch (error) {
        console.error('[v0] Error loading moods:', error);
        alert('Failed to connect to backend. Make sure the Flask server is running on localhost:5000');
    }
}

async function selectMood(mood, element) {
    // Update active state
    document.querySelectorAll('.mood-card').forEach(card => {
        card.classList.remove('active');
    });
    element.classList.add('active');
    
    try {
        console.log("[v0] Fetching recommendations for mood:", mood);
        const response = await fetch(`${API_URL}/recommend`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                mood: mood,
                n_recommendations: 5
            })
        });
        
        const data = await response.json();
        
        if (data.recommendations) {
            displayRecommendations(data.recommendations);
            document.getElementById('recommendationsSection').style.display = 'block';
            console.log("[v0] Recommendations loaded:", data.recommendations.length);
        }
    } catch (error) {
        console.error('[v0] Error fetching recommendations:', error);
        alert('Failed to get recommendations');
    }
}

function displayRecommendations(songs) {
    const songsGrid = document.getElementById('songsGrid');
    songsGrid.innerHTML = '';
    
    songs.forEach(song => {
        const card = document.createElement('div');
        card.className = 'song-card';
        
        card.innerHTML = `
            <h3 class="song-title">${song.title}</h3>
            <p class="song-artist">${song.artist}</p>
            <span class="song-mood">${song.mood}</span>
            <button class="play-btn" onclick="playSong('${song.title}', '${song.artist}', '${song.youtube_url}')">
                ▶ Play on YouTube
            </button>
        `;
        
        songsGrid.appendChild(card);
    });
}

function playSong(title, artist, youtubeUrl) {
    currentSong = { title, artist, youtubeUrl };
    
    // Update player
    document.getElementById('playerTitle').textContent = title;
    document.getElementById('playerArtist').textContent = artist;
    
    // Show player if hidden
    const player = document.getElementById('player');
    if (player.style.display === 'none') {
        player.style.display = 'flex';
    }
    
    // Open YouTube in new window/tab
    window.open(youtubeUrl, '_blank');
    
    console.log("[v0] Playing song:", title);
}

function closePlayer() {
    document.getElementById('player').style.display = 'none';
    currentSong = null;
}
