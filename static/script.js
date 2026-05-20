document.addEventListener('DOMContentLoaded', () => {
    const wordDisplay = document.getElementById('word-display');
    const wrongLettersDisplay = document.getElementById('wrong-letters');
    const livesCountDisplay = document.getElementById('lives-count');
    const keyboardContainer = document.getElementById('keyboard');
    const newGameBtn = document.getElementById('new-game-btn');
    const leaderboardBtn = document.getElementById('leaderboard-btn');
    
    // Dialog Component Bindings
    const gameModal = document.getElementById('game-modal');
    const modalCard = gameModal.querySelector('.modal-card');
    const modalTitle = document.getElementById('modal-title');
    const modalMessage = document.getElementById('modal-message');
    const modalWordReveal = document.getElementById('modal-word-reveal');
    const scoreSubmission = document.getElementById('score-submission');
    const finalScoreDisplay = document.getElementById('final-score');
    const playerNameInput = document.getElementById('player-name');
    const submitScoreBtn = document.getElementById('submit-score-btn');
    const modalCloseBtn = document.getElementById('modal-close-btn');
    
    const leaderboardModal = document.getElementById('leaderboard-modal');
    const leaderboardBody = document.getElementById('leaderboard-body');
    const closeLeaderboardBtn = document.getElementById('close-leaderboard-btn');

    let currentScore = 0;
    let gameActive = false;
    const alphabet = 'abcdefghijklmnopqrstuvwxyz';

    function buildKeyboardUI() {
        keyboardContainer.innerHTML = '';
        alphabet.split('').forEach(char => {
            const btn = document.createElement('button');
            btn.innerText = char;
            btn.classList.add('key');
            btn.setAttribute('id', `letter-${char}`);
            btn.addEventListener('click', () => dispatchGuess(char));
            keyboardContainer.appendChild(btn);
        });
    }

    function clearGraphicArray() {
        for (let i = 0; i < 6; i++) {
            const node = document.getElementById(`part-${i}`);
            if (node) node.classList.remove('visible');
        }
    }

    function paintGraphicMatrix(mistakesCount) {
        for (let i = 0; i < mistakesCount; i++) {
            const node = document.getElementById(`part-${i}`);
            if (node) node.classList.add('visible');
        }
    }

    async function triggerSessionReset() {
        clearGraphicArray();
        buildKeyboardUI();
        playerNameInput.value = '';
        submitScoreBtn.disabled = false;
        gameModal.classList.remove('active');
        modalCard.classList.remove('win', 'lose');
        
        try {
            const res = await fetch('/api/new-game', { method: 'POST' });
            const statusMap = await res.json();
            
            wordDisplay.innerText = statusMap.display;
            wrongLettersDisplay.innerText = '-';
            livesCountDisplay.innerText = 6 - statusMap.lives;
            gameActive = true;
        } catch (err) {
            console.error("Critical Connection Error:", err);
        }
    }

    async function dispatchGuess(character) {
        if (!gameActive) return;
        
        const targetBtn = document.getElementById(`letter-${character}`);
        if (targetBtn) targetBtn.disabled = true;

        try {
            const res = await fetch('/api/guess', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ letter: character })
            });
            const updateMatrix = await res.json();

            wordDisplay.innerText = updateMatrix.display;
            wrongLettersDisplay.innerText = updateMatrix.wrong_letters.join(', ').toUpperCase() || '-';
            livesCountDisplay.innerText = 6 - updateMatrix.lives;
            paintGraphicMatrix(updateMatrix.lives);

            if (targetBtn) {
                if (updateMatrix.wrong_letters.includes(character)) {
                    targetBtn.classList.add('wrong');
                } else {
                    targetBtn.classList.add('correct');
                }
            }

            if (updateMatrix.status === 'won') {
                terminateGameLoop(true, updateMatrix.word, updateMatrix.score);
            } else if (updateMatrix.status === 'lost') {
                terminateGameLoop(false, updateMatrix.word, 0);
            }
        } catch (err) {
            console.error("Transmission Error:", err);
        }
    }

    // Hardware Keyboard Hook
    document.addEventListener('keydown', (event) => {
        const structuralKey = event.key.toLowerCase();
        if (alphabet.includes(structuralKey) && gameActive) {
            const element = document.getElementById(`letter-${structuralKey}`);
            if (element && !element.disabled) {
                dispatchGuess(structuralKey);
            }
        }
    });

    function terminateGameLoop(isVictory, trueWord, scoreMetric) {
        gameActive = false;
        currentScore = scoreMetric;
        modalWordReveal.innerHTML = `TARGET WORD: <strong>${trueWord.toUpperCase()}</strong>`;
        
        if (isVictory) {
            modalTitle.innerText = 'VICTORY DETECTED';
            modalMessage.innerText = 'Decryption complete. Excellent work.';
            modalCard.classList.add('win');
            finalScoreDisplay.innerText = scoreMetric;
            scoreSubmission.style.display = 'block';
        } else {
            modalTitle.innerText = 'SYSTEM COMPROMISED';
            modalMessage.innerText = 'Gallows structural integration complete.';
            modalCard.classList.add('lose');
            scoreSubmission.style.display = 'none';
        }
        gameModal.classList.add('active');
    }

    submitScoreBtn.addEventListener('click', async () => {
        const textVal = playerNameInput.value.trim() || 'Anonymous';
        submitScoreBtn.disabled = true;
        
        try {
            await fetch('/api/leaderboard', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ player_name: textVal, score: currentScore })
            });
            scoreSubmission.style.display = 'none';
            renderLeaderboardView();
        } catch (err) {
            submitScoreBtn.disabled = false;
        }
    });

    async function renderLeaderboardView() {
        leaderboardBody.innerHTML = '<tr><td colspan="4" style="text-align:center;">Querying Engine...</td></tr>';
        leaderboardModal.classList.add('active');
        
        try {
            const res = await fetch('/api/leaderboard');
            const collection = await res.json();
            
            leaderboardBody.innerHTML = '';
            if (collection.length === 0) {
                leaderboardBody.innerHTML = '<tr><td colspan="4" style="text-align:center;">No historical entries registered.</td></tr>';
                return;
            }
            
            collection.forEach((item, index) => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td><strong>#${index + 1}</strong></td>
                    <td>${sanitizeString(item.player_name)}</td>
                    <td style="color: #00f0ff; font-weight: bold;">${item.score}</td>
                    <td style="font-size:12px; color:#627b93;">${item.date}</td>
                `;
                leaderboardBody.appendChild(row);
            });
        } catch (err) {
            leaderboardBody.innerHTML = '<tr><td colspan="4" style="text-align:center; color:#ff007f;">Data Stream Failure.</td></tr>';
        }
    }

    function sanitizeString(raw) {
        return raw.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    newGameBtn.addEventListener('click', triggerSessionReset);
    modalCloseBtn.addEventListener('click', triggerSessionReset);
    leaderboardBtn.addEventListener('click', renderLeaderboardView);
    closeLeaderboardBtn.addEventListener('click', () => leaderboardModal.classList.remove('active'));

    // Launch game configuration
    triggerSessionReset();
});