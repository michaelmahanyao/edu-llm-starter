import os

def pick_model(difficulty: str) -> str:
    difficulty = (difficulty or '').lower()
    if difficulty == 'easy':
        return os.getenv('MODEL_EASY', 'edu-fast-32k')
    if difficulty == 'medium':
        return os.getenv('MODEL_MEDIUM', 'edu-reasoning-8k')
    if difficulty == 'hard':
        return os.getenv('MODEL_HARD', 'edu-vision-8k')
    # default
    return os.getenv('MODEL_MEDIUM', 'edu-reasoning-8k')
