from flask import Flask, render_template, jsonify, request, session
import mysql.connector
import random
import os
import image_check  # Imports your original word_list and assets

app = Flask(__name__)
# Generate a secure key for session encryption
app.secret_key = os.urandom(24)

# ================= CUSTOMIZE YOUR DATABASE CREDENTIALS HERE =================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',               # Replace with your MySQL username
    'password': '4427772552',   # Replace with your MySQL password
    'database': 'hangman_db'
}
# ============================================================================

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    """Validates connection, sets up tables, and populates initial words list."""
    try:
        # Step A: Connect without a database initially to build it if missing
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        conn.close()

        # Step B: Connect to the specific hangman database to set up tables
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id INT AUTO_INCREMENT PRIMARY KEY,
                word VARCHAR(50) NOT NULL UNIQUE
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS leaderboard (
                id INT AUTO_INCREMENT PRIMARY KEY,
                player_name VARCHAR(50) NOT NULL,
                score INT NOT NULL,
                date_played TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Step C: If the database words table is empty, seed it using image_check.py
        cursor.execute("SELECT COUNT(*) FROM words")
        if cursor.fetchone()[0] == 0:
            words_to_insert = [(w.lower().strip(),) for w in image_check.final_words_list]
            cursor.executemany("INSERT IGNORE INTO words (word) VALUES (%s)", words_to_insert)
            conn.commit()
            print("Database initialized and words seeded from image_check.py successfully!")
        
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Database Initialization Notice: {e}")
        print("Running in fallback memory mode. Ensure MySQL Server is active.")

# Run the database setup tool on server startup
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/new-game', methods=['POST'])
def new_game():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT word FROM words ORDER BY RAND() LIMIT 1")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        word = result[0] if result else random.choice(image_check.final_words_list).lower()
    except Exception:
        # Fallback mechanism if database connection fails mid-game
        word = random.choice(image_check.final_words_list).lower()
        
    session['word'] = word
    session['correct_letters'] = []
    session['wrong_letters'] = []
    session['lives'] = 0
    
    display = ["_" for _ in word]
    return jsonify({
        'display': " ".join(display),
        'lives': 0,
        'wrong_letters': [],
        'status': 'playing'
    })

@app.route('/api/guess', methods=['POST'])
def guess():
    if 'word' not in session:
        return jsonify({'error': 'No game session active.'}), 400
        
    data = request.get_json()
    guess = data.get('letter', '').lower()
    
    if not guess or len(guess) != 1 or not guess.isalpha():
        return jsonify({'error': 'Invalid character structure.'}), 400
        
    word = session['word']
    correct_letters = session['correct_letters']
    wrong_letters = session['wrong_letters']
    lives = session['lives']
    
    # Check duplicate guesses
    if guess not in correct_letters and guess not in wrong_letters:
        if guess in word:
            correct_letters.append(guess)
            session['correct_letters'] = correct_letters
        else:
            wrong_letters.append(guess)
            lives += 1
            session['wrong_letters'] = wrong_letters
            session['lives'] = lives
        
    display_list = [letter if letter in correct_letters else "_" for letter in word]
    display_str = " ".join(display_list)
    
    status = 'playing'
    reveal_word = None
    score = 0
    
    if "_" not in display_list:
        status = 'won'
        reveal_word = word
        # Score algorithm matching word difficulty and remaining lives
        score = (6 - lives) * 20 + len(word) * 10
    elif lives >= 6:
        status = 'lost'
        reveal_word = word
        
    return jsonify({
        'display': display_str,
        'lives': lives,
        'wrong_letters': wrong_letters,
        'status': status,
        'word': reveal_word,
        'score': score
    })

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT player_name, score, DATE_FORMAT(date_played, '%Y-%m-%d %H:%i') 
            FROM leaderboard 
            ORDER BY score DESC, date_played DESC 
            LIMIT 10
        """)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        leaderboard = [{'player_name': r[0], 'score': r[1], 'date': r[2]} for r in rows]
        return jsonify(leaderboard)
    except Exception as e:
        return jsonify([])

@app.route('/api/leaderboard', methods=['POST'])
def save_score():
    data = request.get_json()
    player_name = data.get('player_name', 'Anonymous').strip() or 'Anonymous'
    score = data.get('score', 0)
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO leaderboard (player_name, score) VALUES (%s, %s)", (player_name, score))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'status': 'success'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)