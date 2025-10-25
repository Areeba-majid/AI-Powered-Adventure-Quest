import random
import json
from datetime import datetime

class GameEngine:
    def __init__(self):
        self.player_state = {
            'path': None,
            'level': 1,
            'score': 0,
            'personality': {},
            'inventory': [],
            'choices_made': [],
            'joke_preference': None,
            'difficulty': 'medium'
        }
        
        self.story_paths = {
            'mountain': {
                'name': '🏔️ Mountain of Riddles',
                'description': 'Ancient peaks where logic meets laughter',
                'challenges': ['riddle', 'puzzle', 'trivia']
            },
            'ocean': {
                'name': '🌊 Ocean of Secrets', 
                'description': 'Mysterious depths with personalized puzzles',
                'challenges': ['puzzle', 'memory', 'pattern']
            },
            'labyrinth': {
                'name': '🌀 Labyrinth of Mirrors',
                'description': 'A maze that reflects your own mind',
                'challenges': ['logic', 'reflection', 'strategy']
            }
        }

    def start_game(self, path_choice):
        """Initialize game with chosen path"""
        path_key = ['mountain', 'ocean', 'labyrinth'][path_choice - 1]
        self.player_state['path'] = path_key
        self.player_state['start_time'] = datetime.now().isoformat()
        
        return {
            'message': f"Welcome to {self.story_paths[path_key]['name']}!",
            'description': self.story_paths[path_key]['description'],
            'first_challenge': self.generate_challenge(path_key)
        }

    def generate_challenge(self, path_key):
        """Generate adaptive challenge based on path and player state"""
        challenge_type = random.choice(self.story_paths[path_key]['challenges'])
        
        challenges = {
            'riddle': self._generate_riddle(),
            'puzzle': self._generate_puzzle(),
            'trivia': self._generate_trivia(),
            'memory': self._generate_memory_game(),
            'pattern': self._generate_pattern(),
            'logic': self._generate_logic_puzzle(),
            'reflection': self._generate_reflection(),
            'strategy': self._generate_strategy()
        }
        
        return challenges.get(challenge_type, self._generate_riddle())

    def _generate_riddle(self):
        riddles = [
            {
                'question': "I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?",
                'answer': 'echo',
                'type': 'riddle'
            },
            {
                'question': "The more you take, the more you leave behind. What am I?",
                'answer': 'footsteps',
                'type': 'riddle' 
            }
        ]
        return random.choice(riddles)

    def _generate_puzzle(self):
        puzzles = [
            {
                'question': "If you have me, you want to share me. If you share me, you haven't got me. What am I?",
                'answer': 'secret',
                'type': 'puzzle'
            }
        ]
        return random.choice(puzzles)

    def _generate_trivia(self):
        trivia_list = [
            {
                'question': "What is the largest planet in our solar system?",
                'answer': 'jupiter',
                'options': ['Earth', 'Jupiter', 'Saturn', 'Mars'],
                'type': 'trivia'
            }
        ]
        return random.choice(trivia_list)

    def _generate_memory_game(self):
        return {
            'type': 'memory',
            'sequence': [random.choice(['🔴', '🔵', '🟢', '🟡']) for _ in range(4)],
            'instructions': 'Memorize this sequence and repeat it back!'
        }

    def _generate_pattern(self):
        patterns = [
            {
                'sequence': ['🔺', '🔺', '🔻', '🔺', '🔺', '?'],
                'answer': '🔻',
                'type': 'pattern'
            }
        ]
        return random.choice(patterns)

    def _generate_logic_puzzle(self):
        return {
            'question': "A man has 53 socks in his drawer: 21 identical blue, 15 identical black, and 17 identical red. The lights are out and he is completely in the dark. How many socks must he take out to make 100 percent certain he has at least one pair of the same color?",
            'answer': '4',
            'type': 'logic'
        }

    def _generate_reflection(self):
        reflections = [
            {
                'question': "What quality do you value most in a friend?",
                'type': 'reflection',
                'no_correct_answer': True
            }
        ]
        return random.choice(reflections)

    def _generate_strategy(self):
        return {
            'scenario': "You're in a room with three switches. One controls a light in another room. You can only enter the other room once. How do you determine which switch controls the light?",
            'answer': 'turn two switches on, wait, turn one off, then check',
            'type': 'strategy'
        }

    def process_answer(self, challenge, player_answer):
        """Process player's answer and adapt game state"""
        correct = False
        
        if challenge.get('no_correct_answer'):
            # For reflection questions, learn about player personality
            self._update_personality(player_answer)
            correct = True
            response = "Interesting perspective! The Oracle learns more about you..."
        else:
            correct = player_answer.lower().strip() == challenge['answer'].lower()
            response = self._generate_response(correct, challenge)

        # Update game state
        self._update_game_state(correct)
        
        return {
            'correct': correct,
            'response': response,
            'score': self.player_state['score'],
            'level': self.player_state['level'],
            'next_challenge': self.generate_challenge(self.player_state['path']) if correct else challenge
        }

    def _update_personality(self, answer):
        """Update player personality based on their answers"""
        traits = self.player_state['personality']
        
        # Simple personality analysis
        if any(word in answer.lower() for word in ['funny', 'humor', 'laugh']):
            traits['humor_appreciation'] = traits.get('humor_appreciation', 0) + 1
        if any(word in answer.lower() for word in ['honest', 'truth', 'loyal']):
            traits['values_honesty'] = traits.get('values_honesty', 0) + 1
        if any(word in answer.lower() for word in ['smart', 'intelligent', 'wise']):
            traits['values_intelligence'] = traits.get('values_intelligence', 0) + 1

    def _generate_response(self, correct, challenge):
        """Generate adaptive response based on performance"""
        if correct:
            responses = [
                "Brilliant! The Oracle is impressed!",
                "Correct! Your wisdom grows...",
                "Yes! You're mastering these challenges!",
                "Perfect! The path becomes clearer..."
            ]
            return random.choice(responses)
        else:
            responses = [
                "Not quite, but don't give up!",
                "Interesting approach, but try again!",
                "The Oracle senses you're close...",
                "Another perspective might help..."
            ]
            return random.choice(responses)

    def _update_game_state(self, correct):
        """Update player's game state"""
        if correct:
            self.player_state['score'] += 10 * self.player_state['level']
            self.player_state['level'] += 0.1  # Gradual level increase
            
            # Level up every 5 correct answers
            if len(self.player_state['choices_made']) % 5 == 0:
                self.player_state['level'] = int(self.player_state['level']) + 1

        self.player_state['choices_made'].append(correct)

    def get_game_state(self):
        """Return current game state"""
        return self.player_state