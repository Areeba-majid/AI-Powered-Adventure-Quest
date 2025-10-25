let currentChallenge = null;
let selectedPath = null;

function selectPath(pathNumber) {
    selectedPath = pathNumber;
    
    // Update UI
    document.querySelectorAll('.path-card').forEach(card => {
        card.classList.remove('selected');
    });
    event.currentTarget.classList.add('selected');
    
    document.getElementById('start-btn').disabled = false;
}

async function startGame() {
    try {
        const response = await fetch('/start_game', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ path: selectedPath })
        });
        
        const data = await response.json();
        
        // Switch to game screen
        document.getElementById('start-screen').classList.remove('active');
        document.getElementById('game-screen').classList.add('active');
        
        // Display first challenge
        displayChallenge(data.first_challenge);
        
    } catch (error) {
        console.error('Error starting game:', error);
    }
}

function displayChallenge(challenge) {
    currentChallenge = challenge;
    const challengeDisplay = document.getElementById('challenge-display');
    
    let html = '';
    
    switch(challenge.type) {
        case 'riddle':
        case 'puzzle':
        case 'trivia':
        case 'logic':
        case 'strategy':
            html = `
                <h3>${challenge.type.charAt(0).toUpperCase() + challenge.type.slice(1)} Challenge:</h3>
                <p>${challenge.question || challenge.scenario}</p>
            `;
            break;
            
        case 'memory':
            html = `
                <h3>Memory Challenge!</h3>
                <p>${challenge.instructions}</p>
                <div class="memory-sequence">
                    ${challenge.sequence.map(item => 
                        `<div class="memory-item">${item}</div>`
                    ).join('')}
                </div>
                <p><em>Remember this sequence!</em></p>
            `;
            break;
            
        case 'pattern':
            html = `
                <h3>Pattern Recognition</h3>
                <p>What comes next in this pattern?</p>
                <div class="pattern-sequence">
                    ${challenge.sequence.map(item => 
                        `<div>${item}</div>`
                    ).join('')}
                </div>
            `;
            break;
            
        case 'reflection':
            html = `
                <h3>Personal Reflection</h3>
                <p>${challenge.question}</p>
                <p><em>There's no right or wrong answer!</em></p>
            `;
            break;
    }
    
    if (challenge.options) {
        html += `<p>Options: ${challenge.options.join(', ')}</p>`;
    }
    
    challengeDisplay.innerHTML = html;
    document.getElementById('player-answer').value = '';
    document.getElementById('response-message').innerHTML = '';
}

async function submitAnswer() {
    const answer = document.getElementById('player-answer').value.trim();
    
    if (!answer) {
        alert('Please enter an answer!');
        return;
    }
    
    try {
        const response = await fetch('/submit_answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                challenge: currentChallenge,
                answer: answer
            })
        });
        
        const result = await response.json();
        
        // Display response
        const responseElement = document.getElementById('response-message');
        responseElement.innerHTML = result.response;
        responseElement.className = result.correct ? 'response-correct' : 'response-incorrect';
        
        // Update stats
        document.getElementById('score').textContent = result.score;
        document.getElementById('level').textContent = Math.floor(result.level);
        
        // Show next challenge if correct
        if (result.correct) {
            setTimeout(() => {
                displayChallenge(result.next_challenge);
            }, 2000);
        }
        
    } catch (error) {
        console.error('Error submitting answer:', error);
    }
}

async function restartGame() {
    try {
        await fetch('/restart');
        document.getElementById('game-screen').classList.remove('active');
        document.getElementById('start-screen').classList.add('active');
        document.getElementById('start-btn').disabled = true;
        selectedPath = null;
        document.querySelectorAll('.path-card').forEach(card => {
            card.classList.remove('selected');
        });
    } catch (error) {
        console.error('Error restarting game:', error);
    }
}

// Allow Enter key to submit answer
document.getElementById('player-answer').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        submitAnswer();
    }
});